"""Synthetic I05 candidate storage/readback/migration; no product disk activation."""
from dataclasses import replace
import hashlib
import sqlite3
from uuid import uuid4

import pytest

from dd_viewer.backend.index.checkpoint_codec import encode_checkpoint
from dd_viewer.backend.index.persistence import (
    APPLICATION_ID, SCHEMA_VERSION, InvalidIndexBackup, capture_index_backup,
    migrate_identity_checkpoint, restore_index_candidate, verify_index_backup,
)
from dd_viewer.backend.index.store import IndexStore
from dd_viewer.backend.services.common.index import IndexService
from dd_viewer.backend.services.common.parser import ParserService
from dd_viewer.backend.services.common.scanner import ScannerService
from dd_viewer.shared.contracts.query import ResolutionKind
from dd_viewer.shared.models.identity import Fingerprint, SourceRef, SourceType, SourceStatus
from dd_viewer.shared.models.source_scope import SourceScope


def scope_at(root):
    root.mkdir()
    (root / "a.effects.darkest").write_bytes(b"effect: .name hit")
    st = root.stat()
    return SourceScope(SourceRef(uuid4(), SourceType.LOCAL_MOD, uuid4(), 0, SourceStatus.CANDIDATE),
                       root, root_identity=(st.st_dev, st.st_ino))


def refresh(store, scope, generation):
    assert IndexService(ScannerService(), ParserService(), store).refresh(
        scope, expected_revision=0, generation=generation)[1]


def arguments(backup, **overrides):
    args = dict(expected_image_fingerprint=backup.image_fingerprint, checkpoint=backup.checkpoint,
                expected_checkpoint_fingerprint=backup.checkpoint_fingerprint,
                minimum_index_revision=backup.index_revision)
    args.update(overrides)
    return args


def digest(raw):
    return Fingerprint(hashlib.sha256(raw).hexdigest())


def test_index_image_disk_readback_restore_and_rescan(tmp_path):
    scope = scope_at(tmp_path / "source")
    store = IndexStore()
    recovered = None
    try:
        refresh(store, scope, 0)
        ref = store.resolve("effect", "hit", scope.ref.source_id).exact_ref
        assert ref is not None
        raw = (scope.root / "a.effects.darkest").read_bytes()
        backup = capture_index_backup(store)
        assert backup.schema_version == SCHEMA_VERSION
        assert dict(backup.table_counts)["identity_map"] == 1
        assert dict(backup.table_counts)["records"] == 1
        # Test-only filesystem owner, disjoint from synthetic source.
        path = tmp_path / "candidate.sqlite"
        path.write_bytes(backup.image)
        with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as readback:
            assert readback.execute("PRAGMA application_id").fetchone()[0] == APPLICATION_ID
            assert readback.execute("PRAGMA user_version").fetchone()[0] == SCHEMA_VERSION
        persisted = path.read_bytes()
        assert verify_index_backup(persisted, **arguments(backup)) == backup.table_counts
        recovered = restore_index_candidate(persisted, **arguments(backup))
        assert recovered.revision == store.revision + 1
        assert recovered.resolve("effect", "hit", scope.ref.source_id).kind is ResolutionKind.UNKNOWN
        assert recovered.get(ref).metadata["stale"]
        refresh(recovered, scope, 1)
        assert recovered.resolve("effect", "hit", scope.ref.source_id).exact_ref == ref
        assert store.revision == backup.index_revision
        assert path.read_bytes() == persisted
        assert (scope.root / "a.effects.darkest").read_bytes() == raw
    finally:
        if recovered is not None:
            recovered.close()
        store.close()


@pytest.mark.parametrize("retire", [False, True])
def test_checkpoint_schema_v1_v2_migration_preserves_identity(tmp_path, retire):
    scope = scope_at(tmp_path / "source")
    store = IndexStore()
    recovered = None
    try:
        refresh(store, scope, 0)
        ref = store.resolve("effect", "hit", scope.ref.source_id).exact_ref
        if retire:
            store.retire(scope, expected_index_revision=store.revision, expected_generation=0)
        old = store.identity_checkpoint()
        assert old.schema_version == (2 if retire else 1)
        raw, fp = encode_checkpoint(old)
        migrated = migrate_identity_checkpoint(raw, expected_checkpoint_fingerprint=fp,
                                               minimum_index_revision=old.index_revision)
        assert migrated.index_revision == old.index_revision + 1
        assert dict(migrated.table_counts)["records"] == 0
        assert dict(migrated.table_counts)["identity_map"] == len(old.entries)
        recovered = restore_index_candidate(migrated.image, **arguments(migrated))
        new = recovered.identity_checkpoint()
        assert new.entries == old.entries and new.retired_source_ids == old.retired_source_ids
        if retire:
            with pytest.raises(ValueError, match="retired"):
                recovered.prepare(scope, 0)
        else:
            refresh(recovered, scope, 0)
            assert recovered.resolve("effect", "hit", scope.ref.source_id).exact_ref == ref
    finally:
        if recovered is not None:
            recovered.close()
        store.close()


def test_backup_rejects_pending_writer_corruption_and_old_revision(tmp_path):
    scope = scope_at(tmp_path / "source")
    store = IndexStore()
    try:
        refresh(store, scope, 0)
        backup = capture_index_backup(store)
        store.prepare(scope, 1)
        with pytest.raises(InvalidIndexBackup, match="pending"):
            capture_index_backup(store)
        store.abort(scope, 1)
        for image, args in (
            (backup.image + b"x", arguments(backup)),
            (backup.image, arguments(backup, minimum_index_revision=backup.index_revision + 1)),
        ):
            with pytest.raises(InvalidIndexBackup):
                restore_index_candidate(image, **args)
        different = IndexStore()
        try:
            other = capture_index_backup(different)
            with pytest.raises(InvalidIndexBackup, match="checkpoint mismatch"):
                restore_index_candidate(backup.image, **arguments(backup, checkpoint=other.checkpoint,
                    expected_checkpoint_fingerprint=other.checkpoint_fingerprint, minimum_index_revision=0))
        finally:
            different.close()
        assert store.revision == backup.index_revision
    finally:
        store.close()


@pytest.mark.parametrize("mutation", [
    "PRAGMA user_version=99",
    "CREATE TABLE unexpected(value TEXT)",
    "UPDATE records SET payload='{}'",
    "INSERT INTO index_meta VALUES(99)",
    "UPDATE identity_map SET tombstone=1",
])
def test_verified_digest_does_not_bypass_schema_content_validation(tmp_path, mutation):
    scope = scope_at(tmp_path / "source")
    store = IndexStore()
    modified = IndexStore()
    try:
        refresh(store, scope, 0)
        backup = capture_index_backup(store)
        modified._db.deserialize(backup.image)
        modified._db.execute(mutation)
        modified._db.commit()
        changed = modified._db.serialize()
        with pytest.raises(InvalidIndexBackup):
            verify_index_backup(changed, **arguments(backup, expected_image_fingerprint=digest(changed)))
        assert verify_index_backup(backup.image, **arguments(backup)) == backup.table_counts
    finally:
        modified.close()
        store.close()
