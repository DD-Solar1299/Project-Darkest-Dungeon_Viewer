"""I12 synthetic app-only diagnostic persistence, existing A19 behavior."""
from dataclasses import replace
from contextlib import closing
from uuid import uuid4
import sqlite3
import pytest

from dd_viewer.backend.runtime.durable_diagnostics import IsolatedDiagnosticService
from dd_viewer.backend.runtime.diagnostic_codec import encode_diagnostics, decode_diagnostics
from dd_viewer.backend.runtime.diagnostic_storage import SessionDiagnosticStorage
from dd_viewer.shared.contracts.task import TaskRef, TaskState, TaskEvent
from dd_viewer.shared.contracts.read_session import ReadOperation, SourceUpdate, SourceRow
from dd_viewer.shared.contracts.result import Result, ResultStatus
from dd_viewer.shared.models.identity import RevisionContext, SourceRef, SourceType, SourceStatus
from dd_viewer.shared.errors import ErrorInfo, ErrorCode, ErrorCategory, Severity
from dd_viewer.shared.models.diagnostics import DiagnosticLog


def _queued(service, source=None, revision=0):
    ref = TaskRef(uuid4(),TaskState.QUEUED,0,RevisionContext(source_revision=revision))
    event = TaskEvent(ref,0,"task.queued")
    assert service.record_task(event,ReadOperation.REFRESH,source).status is ResultStatus.OK
    return ref


def _terminal(service, ref, source, result):
    state = {ResultStatus.OK:TaskState.SUCCEEDED,ResultStatus.PARTIAL:TaskState.PARTIAL,
             ResultStatus.ERROR:TaskState.FAILED}[result.status]
    return service.record_task(TaskEvent(replace(ref,state=state),1,"task.done",
        result_ref=ref.operation_id),ReadOperation.REFRESH,source,
        replace(result,operation_id=ref.operation_id))


def _warning():
    return Result(ResultStatus.PARTIAL,warnings=(ErrorInfo(
        ErrorCode.IO_ERROR,ErrorCategory.SOURCE,Severity.WARNING,"source.refresh_not_published"),))


def test_clean_reopen_dedup_and_log_deletion_independent_of_issues():
    with IsolatedDiagnosticService() as service:
        sid = uuid4()
        for _ in range(2):
            assert _terminal(service,_queued(service,sid),sid,_warning()).status is ResultStatus.OK
        before = service.snapshot().data
        assert before.issue_count == 1 and before.issues[0].occurrences == 2
        with IsolatedDiagnosticService._attach_fixture(service._fixture_locator()) as reopened:
            assert reopened.snapshot().data == before
            assert reopened.delete_logs(None,confirmed=False).status is ResultStatus.ERROR
            assert reopened.delete_logs(None,confirmed=True).data.logs == ()
            assert reopened.snapshot().data.issues == before.issues
        with IsolatedDiagnosticService._attach_fixture(service._fixture_locator()) as again:
            assert again.snapshot().data.logs == ()
            assert again.snapshot().data.issue_count == 1


def test_redaction_persisted_without_raw_results_or_paths():
    with IsolatedDiagnosticService() as service:
        ref = _queued(service)
        error = ErrorInfo(ErrorCode.IO_ERROR,ErrorCategory.IO,Severity.ERROR,
                          "C:/private/secret-token",safe_context={"token":"secret-token"})
        original = Result(ResultStatus.ERROR,errors=(error,))
        assert _terminal(service,ref,None,original).status is ResultStatus.OK
        state, rev, seen, raw = service._read()
        assert b"secret-token" not in raw and b"C:/private" not in raw
        assert b"diagnostics.redacted" in raw
        assert decode_diagnostics(raw)[1:] == (rev, seen)
        assert original.errors[0] == error


def test_exact_refresh_resolution_survives_reopen():
    with IsolatedDiagnosticService() as service:
        sid = uuid4()
        _terminal(service,_queued(service,sid),sid,_warning())
        with IsolatedDiagnosticService._attach_fixture(service._fixture_locator()) as again:
            ref = SourceRef(sid,SourceType.USER_CUSTOM,uuid4(),1,SourceStatus.CANDIDATE)
            def success(rev):
                return Result(ResultStatus.OK,SourceUpdate((SourceRow(replace(ref,source_revision=rev),
                    "private path",SourceStatus.CANDIDATE,"READY",1),),
                    message_key="source.refresh_committed"))
            _terminal(again,_queued(again,sid,1),sid,success(1))
            assert again.snapshot().data.issue_count == 1
            _terminal(again,_queued(again,sid,0),sid,success(0))
            assert again.snapshot().data.issue_count == 0
        assert service.snapshot().data.issues[0].resolved_at is not None


def test_restart_historical_active_is_unknown_not_running_or_failed():
    with IsolatedDiagnosticService() as service:
        ref = _queued(service)
        with IsolatedDiagnosticService._attach_fixture(service._fixture_locator()) as again:
            result = again.snapshot()
            assert result.status is ResultStatus.PARTIAL and result.data.issue_count is None
            assert result.data.tasks == ()
            assert again.inspect_fixture()["historical_active"] == (ref.operation_id,)
            assert again.record_task(TaskEvent(ref,0,"task.queued"),ReadOperation.REFRESH,None).status is ResultStatus.ERROR
            assert _terminal(again,ref,None,Result(ResultStatus.OK)).status is ResultStatus.ERROR


def test_overflow_and_truncation_persist_without_false_zero():
    with IsolatedDiagnosticService(log_limit=2,issue_limit=1) as service:
        for _ in range(2):
            sid = uuid4()
            _terminal(service,_queued(service,sid),sid,_warning())
        with IsolatedDiagnosticService._attach_fixture(service._fixture_locator()) as again:
            data = again.snapshot().data
            assert data.issue_count is None and data.log_truncated and len(data.logs) == 2
            assert again.delete_logs(None,confirmed=True).data.issue_count is None


def test_evicted_task_cannot_be_replayed_as_new():
    with IsolatedDiagnosticService(task_limit=1) as service:
        ref = _queued(service)
        _terminal(service,ref,None,Result(ResultStatus.OK))
        _terminal(service,_queued(service),None,Result(ResultStatus.OK))
        assert len(service.snapshot().data.tasks) == 1
        assert service.record_task(TaskEvent(ref,0,"task.queued"),ReadOperation.REFRESH,None).status is ResultStatus.ERROR


@pytest.mark.parametrize("point", ["diagnostics:before_commit","diagnostics:after_commit"])
def test_transaction_failure_and_clean_reopen_without_recursive_log(point):
    with IsolatedDiagnosticService() as service:
        before = service.inspect_fixture()["revision"]
        def fail(label):
            if label == point:
                raise OSError("private failure text")
        service._checkpoint = fail
        result = service.lifecycle_failure()
        assert result.status is ResultStatus.ERROR and result.data is None
        assert "private failure text" not in repr(result)
        if point.endswith("after_commit"):
            assert service.snapshot().status is ResultStatus.ERROR
        else:
            view = service.snapshot()
            assert view.status is ResultStatus.PARTIAL and view.data.issue_count is None
        with IsolatedDiagnosticService._attach_fixture(service._fixture_locator()) as again:
            committed = point.endswith("after_commit")
            assert again.inspect_fixture()["revision"] == before + int(committed)
            assert again.snapshot().data.issue_count == int(committed)


@pytest.mark.parametrize("mode", ["missing","schema","envelope","sidecar"])
def test_missing_or_damaged_store_never_becomes_empty(mode):
    with IsolatedDiagnosticService() as service:
        service.lifecycle_failure()
        if mode == "missing":
            service._path.unlink()
        elif mode == "sidecar":
            (service._root/"diagnostics.sqlite3-journal").write_bytes(b"uncertain")
        else:
            with closing(sqlite3.connect(service._path)) as con:
                if mode == "schema":
                    con.execute("PRAGMA user_version=2")
                else:
                    con.execute("UPDATE diagnostic_snapshot SET envelope=?",(b"corrupt",))
                con.commit()
        assert service.snapshot().status is ResultStatus.ERROR
        assert service.lifecycle_failure().status is ResultStatus.ERROR
        if mode == "missing":
            assert not service._path.exists()


def test_codec_rejects_unapproved_message_key_and_wrong_schema():
    from datetime import datetime,timezone
    state = SessionDiagnosticStorage()
    state.logs.append(DiagnosticLog(uuid4(),datetime.now(timezone.utc).isoformat(),
                     Severity.INFO,"private raw message",None,None,None))
    with pytest.raises(ValueError):
        encode_diagnostics(state,0,())
    raw = encode_diagnostics(SessionDiagnosticStorage(),0,())
    with pytest.raises(ValueError):
        decode_diagnostics(raw+b" ")

def test_capacity_refusal_marks_same_session_incomplete_without_dropping_live_tasks():
    with IsolatedDiagnosticService(task_limit=1) as service:
        first = _queued(service)
        second = TaskRef(uuid4(),TaskState.QUEUED,0,RevisionContext())
        refused = service.record_task(TaskEvent(second,0,"task.queued"),ReadOperation.REFRESH,None)
        assert refused.status is ResultStatus.ERROR
        view = service.snapshot()
        assert view.status is ResultStatus.PARTIAL and view.data.issue_count is None
        assert tuple(row.task for row in view.data.tasks) == (first,)
        assert service.inspect_fixture()["seen_operations"] == 1
        assert service.inspect_fixture()["session_incomplete"]
        assert _terminal(service,first,None,Result(ResultStatus.OK)).status is ResultStatus.PARTIAL
