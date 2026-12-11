"""Native I09 integration tests; never writes game/mod paths."""
import multiprocessing as mp
import os
from pathlib import Path
import shutil
import sys

import pytest

from dd_viewer.backend.services.common.export_coordination import NativeExportCoordinator
from dd_viewer.backend.workspace.windows_path_guard import PathSafetyError
from test_export_staging import scenario, _replacement, _package_preview, _publication_proposal

pytestmark = pytest.mark.skipif(sys.platform != "win32", reason="Windows native coordination")


def _writer(pipe, ready, release, crash):
    generator = scenario.__wrapped__()
    try:
        staging, _, result, proposal, approval = _replacement(next(generator))
        with NativeExportCoordinator(staging) as coord:
            pipe.send(coord._fixture_locator())
            pipe.close()
            def checkpoint(point):
                if point == "publication:after_old_move":
                    ready.set()
                    if not release.wait(30):
                        raise RuntimeError("writer timeout")
                    if crash:
                        os._exit(79)
            coord.publish_package_fixture(result, proposal, approval=approval,
                                          confirm=lambda *_: True, checkpoint=checkpoint)
            # Keep the private fixture for the supervising parent.
            os._exit(0)
    finally:
        generator.close()


def _recovery_worker(locator, ready, release, crash):
    with NativeExportCoordinator._attach_fixture(locator) as coord:
        def checkpoint(point):
            if point == "recovery:after_intent":
                ready.set()
                if not release.wait(30):
                    raise RuntimeError("recovery timeout")
                if crash:
                    os._exit(81)
        assert coord.reconcile_publication_fixture(confirm=lambda _: True,
                                                  checkpoint=checkpoint) == "ABORTED"


def _reader(locator, ready, release):
    with NativeExportCoordinator._attach_fixture(locator) as coord:
        with coord._native(exclusive=False):
            ready.set()
            if not release.wait(30):
                raise RuntimeError("reader timeout")


def _finish(process, release, expected):
    release.set()
    process.join(40)
    try:
        assert not process.is_alive()
        assert process.exitcode == expected
    finally:
        if process.is_alive():
            process.kill()
            process.join(5)
        process.close()


def _cleanup(locator):
    if locator is not None:
        raw, lock, sentinel, _, _ = locator
        for path in (raw[0], Path(lock.path), Path(sentinel[0].path)):
            if path.exists():
                shutil.rmtree(path)


@pytest.mark.parametrize("crash", [False, True])
def test_writer_excludes_recovery_and_inspection_then_exit_releases_lock(crash):
    ctx = mp.get_context("spawn")
    parent, child = ctx.Pipe(duplex=False)
    ready, release = ctx.Event(), ctx.Event()
    process = ctx.Process(target=_writer, args=(child, ready, release, crash))
    locator = None
    process.start()
    child.close()
    try:
        assert parent.poll(30)
        locator = parent.recv()
        assert ready.wait(30)
        with NativeExportCoordinator._attach_fixture(locator) as contender:
            for method in (contender.inspect_recovery_fixture,
                           contender.retained_publication_receipts,
                           lambda: contender.reconcile_publication_fixture(confirm=lambda _: True)):
                with pytest.raises(PathSafetyError, match="coordination_busy"):
                    method()
            # Same native gate used by a competing publication owner.
            with pytest.raises(PathSafetyError, match="coordination_busy"):
                with contender._native(exclusive=True):
                    pytest.fail("second writer entered")
            with pytest.raises(PermissionError):
                contender.publish_package_fixture(None, None, approval=None, confirm=lambda *_: True)
    finally:
        parent.close()
        try:
            _finish(process, release, 79 if crash else 0)
        except BaseException:
            _cleanup(locator)
            raise
    try:
        with NativeExportCoordinator._attach_fixture(locator) as reopened:
            assert reopened.inspect_recovery_fixture()[0] == ("RESTORE_OLD" if crash else "CONFIRMED")
            if crash:
                assert reopened.reconcile_publication_fixture(confirm=lambda _: True) == "ABORTED"
            assert len(reopened.retained_publication_receipts()) == (1 if crash else 2)
    finally:
        _cleanup(locator)


@pytest.mark.parametrize("crash", [False, True])
def test_two_recovery_processes_cannot_restore_same_destination(scenario, crash):
    staging, first, result, proposal, approval = _replacement(scenario)
    with NativeExportCoordinator(staging) as coord:
        def interrupt(point):
            if point == "publication:after_old_move":
                raise OSError("interrupted")
        with pytest.raises(OSError):
            coord.publish_package_fixture(result, proposal, approval=approval,
                                          confirm=lambda *_: True, checkpoint=interrupt)
        locator = coord._fixture_locator()
        ctx = mp.get_context("spawn")
        ready, release = ctx.Event(), ctx.Event()
        proc = ctx.Process(target=_recovery_worker, args=(locator, ready, release, crash))
        proc.start()
        try:
            assert ready.wait(30)
            with NativeExportCoordinator._attach_fixture(locator) as contender:
                with pytest.raises(PathSafetyError, match="coordination_busy"):
                    contender.reconcile_publication_fixture(confirm=lambda _: True)
                with pytest.raises(PathSafetyError, match="coordination_busy"):
                    contender.prior_observation()
        finally:
            _finish(proc, release, 81 if crash else 0)
        with NativeExportCoordinator._attach_fixture(locator) as reopened:
            if crash:
                assert reopened.inspect_recovery_fixture()[0] == "RESTORE_OLD"
                assert reopened.reconcile_publication_fixture(confirm=lambda _: True) == "ABORTED"
            assert reopened.retained_publication_receipts() == (first,)
            assert reopened.prior_observation().files == first.files
        assert coord.prior_observation().files == first.files
        assert coord.retained_publication_receipts() == (first,)


def test_shared_reader_allows_lookup_but_blocks_publication(scenario):
    staging, _, candidate = _package_preview(scenario)
    with NativeExportCoordinator(staging) as coord:
        result = coord.materialize_package_fixture(candidate, confirm=lambda *_: True)
        proposal, approval = _publication_proposal(staging, candidate.proposal)
        ctx = mp.get_context("spawn")
        ready, release = ctx.Event(), ctx.Event()
        proc = ctx.Process(target=_reader, args=(coord._fixture_locator(), ready, release))
        proc.start()
        try:
            assert ready.wait(30)
            assert coord.inspect_recovery_fixture()[0] == "IDLE"
            with pytest.raises(PathSafetyError, match="coordination_busy"):
                coord.publish_package_fixture(result, proposal, approval=approval, confirm=lambda *_: True)
            assert not (staging._root / staging.destination.folder).exists()
        finally:
            _finish(proc, release, 0)
        assert coord.publish_package_fixture(result, proposal, approval=approval,
                                             confirm=lambda *_: True).fixture_status == "PUBLISHED_FIXTURE"


def test_replaced_anchor_rejected_before_recovery(scenario):
    staging, _, _ = _package_preview(scenario)
    # Owner cleanup cannot use a replaced anchor; restore exact original first.
    with NativeExportCoordinator(staging) as coord:
        anchor = Path(coord._root.path) / "destination.bin"
        old = anchor.with_suffix(".old")
        anchor.rename(old)
        anchor.write_bytes(b"\x00")
        try:
            with NativeExportCoordinator._attach_fixture(coord._fixture_locator()) as contender:
                with pytest.raises(PathSafetyError, match="path_observation_changed"):
                    contender.inspect_recovery_fixture()
        finally:
            anchor.unlink()
            old.rename(anchor)

def test_second_owner_cannot_provision_independent_lock(scenario):
    staging, _, _ = _package_preview(scenario)
    with NativeExportCoordinator(staging) as coord:
        with pytest.raises(ValueError, match="already owned"):
            NativeExportCoordinator(staging)
        assert coord.inspect_recovery_fixture()[0] == "IDLE"
