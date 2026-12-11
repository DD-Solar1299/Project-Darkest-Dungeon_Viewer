"""Independent disk backup and nonmutating restore preview fixtures."""
import sys
from dataclasses import replace
from uuid import uuid4
import pytest

from dd_viewer.backend.workspace.durable_coordination import NativeFixtureCoordinator
from dd_viewer.shared.models.identity import Fingerprint
from dd_viewer.shared.models.transaction import CurrentPointer, JournalEntry, JournalState as S, CommitPlan
from dd_viewer.shared.models.workspace import WorkspaceFile, WorkspaceRef, WorkspaceSnapshot, WorkspaceDraft, files_fingerprint

pytestmark = pytest.mark.skipif(sys.platform != "win32", reason="native Windows coordination")


def prepared(previous=None, content=b"one"):
    uid = previous.ref.workspace_id if previous else uuid4()
    rev = previous.ref.revision + 1 if previous else 0
    tx = uuid4()
    snap = WorkspaceSnapshot(WorkspaceRef(uid, rev), rev - 1 if rev else None,
                             tx, (WorkspaceFile(uuid4(), "fixture.bin", content),))
    pointer = CurrentPointer(snap.ref, tx, snap.fingerprint)
    plan = CommitPlan(uuid4(), tx, uid, previous, rev, Fingerprint("a" * 64),
                      pointer, 1, "synthetic")
    return JournalEntry(plan, S.PREPARED, uuid4()), snap


def draft(snap):
    return WorkspaceDraft(snap.ref.workspace_id, snap.ref, files_fingerprint(snap.files),
                          1, snap.files)


def test_physical_backup_reopen_restore_and_manual_protection():
    with NativeFixtureCoordinator() as coord:
        j, s = prepared()
        first = coord.publish_fixture(j, s)
        with pytest.raises(PermissionError):
            coord.create_backup_fixture(s.ref, confirm=lambda *_: False)
        assert coord.create_backup_fixture(s.ref, confirm=lambda *_: True) == s.ref
        assert coord.protect_backup_fixture(s.ref, confirm=lambda *_: True) == s.ref
        before = coord._vault.path.read_bytes()
        new, n = prepared(first.committed, b"two")
        coord.publish_fixture(new, n)
        pointer = coord._disk._path("current").read_bytes()
        with NativeFixtureCoordinator._attach_fixture(coord._fixture_locator()) as reopened:
            assert reopened.list_backups_fixture()[0][2] is True
            restored = reopened.preview_restore_fixture(draft(n), backup_ref=s.ref)
            assert restored.result.files == s.files
            assert restored.result.base_ref == n.ref and restored.result.dirty
            assert restored.expected_current == n.ref
            assert reopened.checkpoint_retention()["protected_revisions"] == (0, 1)
        assert coord._vault.path.read_bytes() == before
        assert coord._disk._path("current").read_bytes() == pointer


def test_dirty_draft_requires_exact_recovery_copy_and_reopens():
    with NativeFixtureCoordinator() as coord:
        j, s = prepared()
        first = coord.publish_fixture(j, s)
        coord.create_backup_fixture(s.ref, confirm=lambda *_: True)
        new, n = prepared(first.committed, b"two")
        coord.publish_fixture(new, n)
        clean = draft(n)
        dirty = replace(clean, files=(WorkspaceFile(uuid4(), "fixture.bin", b"unsaved"),))
        with pytest.raises(ValueError, match="protect current"):
            coord.preview_restore_fixture(dirty, backup_ref=s.ref)
        record = coord.capture_recovery_fixture(dirty, confirm=lambda *_: True)
        with NativeFixtureCoordinator._attach_fixture(coord._fixture_locator()) as reopened:
            assert reopened.capture_recovery_fixture(dirty, confirm=lambda *_: True) == record
            assert reopened.preview_restore_fixture(dirty, backup_ref=s.ref).result.files == s.files
            assert reopened.preview_restore_fixture(clean, recovery_id=record.recovery_id).result.files == dirty.files
        assert coord._disk._observed_current()[0].ref == n.ref


@pytest.mark.parametrize("variant", ["missing", "corrupt"])
def test_vault_failure_does_not_reinitialize(variant):
    with NativeFixtureCoordinator() as coord:
        j, s = prepared()
        first = coord.publish_fixture(j, s)
        coord.create_backup_fixture(s.ref, confirm=lambda *_: True)
        if variant == "missing":
            coord._vault.path.unlink()
        else:
            coord._vault.path.write_bytes(b"corrupt")
        new, n = prepared(first.committed)
        with pytest.raises((ValueError, OSError)):
            coord.publish_fixture(new, n)
        assert not coord._disk._path("journal", new.plan.transaction_id).exists()


def test_snapshot_lock_anchor_replacement_denied():
    with NativeFixtureCoordinator() as coord:
        j, s = prepared()
        coord.publish_fixture(j, s)
        from pathlib import Path
        slot = Path(coord._root.path) / coord._slot_name(0)
        slot.rename(slot.with_suffix(".old"))
        slot.write_bytes(b"\x00")
        from dd_viewer.backend.workspace.windows_path_guard import PathSafetyError
        with pytest.raises(PathSafetyError, match="path_observation_changed"):
            with coord.reader(s.ref.workspace_id):
                pytest.fail("replaced lease anchor accepted")

def test_restore_apply_rechecks_preview_and_commits_only_as_new_revision():
    with NativeFixtureCoordinator() as coord:
        j, old = prepared()
        first = coord.publish_fixture(j, old)
        coord.create_backup_fixture(old.ref, confirm=lambda *_: True)
        j2, current = prepared(first.committed, b"current")
        second = coord.publish_fixture(j2, current)
        clean = draft(current)
        preview = coord.preview_restore_fixture(clean, backup_ref=old.ref)
        pointer = coord._disk._path("current").read_bytes()
        with pytest.raises(PermissionError):
            coord.apply_restore_fixture(clean, preview, backup_ref=old.ref, confirm=lambda _: False)
        with pytest.raises(ValueError, match="preview changed"):
            coord.apply_restore_fixture(replace(clean, generation=2), preview,
                                        backup_ref=old.ref, confirm=lambda _: True)
        result = coord.apply_restore_fixture(clean, preview, backup_ref=old.ref, confirm=lambda _: True)
        assert result == preview.result and result.dirty
        assert coord._disk._path("current").read_bytes() == pointer
        # Separate synthetic commit, not a hidden effect of restore application.
        j3, candidate = prepared(second.committed)
        candidate = replace(candidate, files=result.files)
        proposed = CurrentPointer(candidate.ref, candidate.transaction_id, candidate.fingerprint)
        j3 = replace(j3, plan=replace(j3.plan, proposed=proposed,
                     generation=result.generation, draft_fingerprint=result.fingerprint))
        saved = coord.publish_fixture(j3, candidate)
        assert saved.committed.ref.revision == 2
        with coord.reader(old.ref.workspace_id) as lease:
            assert coord.read(lease).files == old.files
        with coord.reader(old.ref.workspace_id, ref=current.ref) as lease:
            assert coord.read(lease) == current
