"""I11 private app-only fixture, existing service and codec integration."""
from dataclasses import replace
from uuid import uuid4
import json
import pytest

from dd_viewer.backend.settings.durable_preferences import IsolatedPreferencesStorage
from dd_viewer.backend.settings.preferences_codec import encode_preferences, decode_preferences
from dd_viewer.backend.services.common.settings import SettingsService
from dd_viewer.backend.services.common.favorites import FavoriteService
from dd_viewer.shared.models.preferences import SettingsSnapshot, SettingsPatch, FavoriteTarget, FavoriteKind, Pin
from dd_viewer.shared.models.identity import RecordRef, SourceType
from dd_viewer.shared.models.build_library import BuildDraft, UserHeroMetadata
from dd_viewer.shared.models.hero_build import BuildSelection, StatOverride
from dd_viewer.shared.models.registered_hero_relations import RegisteredRelationDraft, RegisteredRelationKind, RegisteredRelation, RegisteredRelationLibrary


def hero(name="one"):
    return RecordRef("hero_class", uuid4(), name, SourceType.LOCAL_MOD, uuid4(), record_revision=2)


def test_existing_service_roundtrip_keeps_independent_collections_and_language():
    with IsolatedPreferencesStorage(SettingsSnapshot(game_language="koreana")) as store:
        service = SettingsService(store)
        favorites = FavoriteService(store, menu_routes=("home",))
        ref = hero()
        target = FavoriteTarget(FavoriteKind.RECORD, record_ref=ref)
        assert service.apply(SettingsPatch(0, (("theme", "light"),))).data.revision == 1
        assert favorites.add(target, expected_revision=0).data.revision == 1
        assert favorites.set_pin(Pin("hero.list", ref), True, expected_revision=1).data.revision == 2
        assert service.remember_search("session only").data == ("session only",)
        with IsolatedPreferencesStorage._attach_fixture(store._fixture_locator()) as reopened:
            assert reopened.settings().theme == "light"
            assert reopened.settings().game_language == "koreana"
            assert reopened.settings().ui_language == "english"
            assert reopened.favorites().entries[0].target == target
            assert reopened.favorites().pins == (Pin("hero.list", ref),)
            assert reopened.history() == ()
            assert reopened.build_library().revision == 0
            assert (reopened._root / "settings-backup-0.json").exists()


def test_build_metadata_unresolved_refs_and_registered_relations_roundtrip():
    with IsolatedPreferencesStorage(SettingsSnapshot()) as store:
        service = SettingsService(store)
        ref = hero()
        selection = BuildSelection(3, direct_mode=True, overrides=(StatOverride("Max HP", ("22",)),))
        draft = BuildDraft("Fixture build", ref, selection, 4)
        assert service.save_build(draft, expected_revision=0, confirmed=True).data.revision == 1
        metadata = UserHeroMetadata(ref, primary=("딜러",), tags=("fixture",))
        assert service.save_hero_metadata(metadata, expected_revision=1, confirmed=True).data.revision == 2
        relation = RegisteredRelation(uuid4(), 0, RegisteredRelationDraft(ref, hero("two"),
                      RegisteredRelationKind.USER, "Fixture", "Description", "User evidence"))
        prior = store.registered_relations()
        store.replace_registered_relations(prior, RegisteredRelationLibrary(1, (relation,)))
        with IsolatedPreferencesStorage._attach_fixture(store._fixture_locator()) as reopened:
            saved = reopened.build_library()
            assert saved == store.build_library() and saved.records[0].draft == draft
            assert saved.records[0].draft.dependency_status == "RECHECK_REQUIRED"
            assert not saved.records[0].execution_allowed
            assert saved.metadata == (metadata,)
            assert reopened.registered_relations().records[0].authority == "USER_REGISTERED_UNVERIFIED"


def test_stale_cas_cannot_overwrite_newer_collection():
    with IsolatedPreferencesStorage(SettingsSnapshot()) as store:
        prior = store.settings()
        updated = replace(prior, revision=1, theme="light")
        store.replace_settings(prior, updated)
        with pytest.raises(ValueError, match="stale"):
            store.replace_settings(prior, replace(prior, revision=1, theme="system"))
        assert store.settings() == updated
        assert store.favorites().revision == 0


@pytest.mark.parametrize("point", ["preferences:after_stage", "preferences:after_backup", "preferences:after_replace"])
def test_interrupted_write_blocks_only_affected_collection(point):
    with IsolatedPreferencesStorage(SettingsSnapshot()) as store:
        prior = store.settings()
        updated = replace(prior, revision=1, theme="light")
        def fail(label):
            if label == point:
                raise OSError("injected")
        with pytest.raises(OSError):
            store.replace_fixture("settings", prior, updated, checkpoint=fail)
        raw = (store._root / "settings.json").read_bytes()
        assert decode_preferences("settings", raw) == (updated if point.endswith("replace") else prior)
        with IsolatedPreferencesStorage._attach_fixture(store._fixture_locator()) as reopened:
            with pytest.raises(ValueError, match="recovery required"):
                reopened.settings()
            assert reopened.favorites().revision == 0


@pytest.mark.parametrize("mode", ["missing", "corrupt", "backup_missing"])
def test_unreadable_is_not_default_or_empty(mode):
    with IsolatedPreferencesStorage(SettingsSnapshot()) as store:
        prior = store.settings()
        store.replace_settings(prior, replace(prior, revision=1, theme="light"))
        path = store._root / ("settings-backup-0.json" if mode == "backup_missing" else "settings.json")
        if mode == "corrupt":
            path.write_bytes(b"invalid")
        else:
            path.unlink()
        with IsolatedPreferencesStorage._attach_fixture(store._fixture_locator()) as reopened:
            with pytest.raises((ValueError, OSError)):
                reopened.settings()
            assert reopened.favorites().revision == 0


def test_codec_rejects_wrong_owner_schema_and_authority():
    raw = encode_preferences("settings", SettingsSnapshot())
    with pytest.raises(ValueError):
        decode_preferences("favorites", raw)
    value = json.loads(raw)
    value[0][0] = 2
    with pytest.raises(ValueError):
        decode_preferences("settings", json.dumps(value).encode())
    with pytest.raises(ValueError):
        decode_preferences("settings", raw + b" ")

def _crash_preferences(pipe, point):
    import os
    with IsolatedPreferencesStorage(SettingsSnapshot()) as store:
        pipe.send(store._fixture_locator())
        pipe.close()
        prior = store.settings()
        def crash(label):
            if label == point:
                os._exit(79)
        store.replace_fixture("settings", prior, replace(prior, revision=1, theme="light"),
                              checkpoint=crash)
        os._exit(80)


@pytest.mark.parametrize("point", ["preferences:after_stage", "preferences:after_backup",
                                   "preferences:before_replace", "preferences:after_replace"])
def test_actual_process_restart_and_exact_recovery(point):
    import multiprocessing as mp
    import shutil
    ctx = mp.get_context("spawn")
    parent, child = ctx.Pipe(duplex=False)
    proc = ctx.Process(target=_crash_preferences, args=(child, point))
    locator = None
    proc.start()
    child.close()
    try:
        assert parent.poll(30)
        locator = parent.recv()
        proc.join(30)
        assert proc.exitcode == 79
        committed = point.endswith("after_replace")
        with IsolatedPreferencesStorage._attach_fixture(locator) as reopened:
            obs = reopened.inspect_recovery_fixture("settings")
            assert obs[0] == ("CONFIRM_NEW" if committed else "ABORT_OLD_INTACT")
            with pytest.raises(PermissionError):
                reopened.reconcile_fixture("settings", confirm=lambda _: False)
            receipt = reopened.reconcile_fixture("settings", confirm=lambda _: True)
            assert receipt.state == ("COMMITTED" if committed else "ABORTED")
            assert reopened.settings().revision == int(committed)
            assert reopened.favorites().revision == 0
        with IsolatedPreferencesStorage._attach_fixture(locator) as again:
            assert again.retained_receipts_fixture("settings") == (receipt,)
            prior = again.settings()
            again.replace_settings(prior, replace(prior, revision=prior.revision+1, theme="system"))
            assert again.settings().revision == int(committed)+1
    finally:
        parent.close()
        if proc.is_alive():
            proc.kill()
            proc.join(5)
        proc.close()
        if locator is not None:
            shutil.rmtree(locator[0])


@pytest.mark.parametrize("point", ["recovery:after_intent", "recovery:after_retain"])
def test_interrupted_abort_can_resume(point):
    with IsolatedPreferencesStorage(SettingsSnapshot()) as store:
        prior = store.settings()
        def fail(label):
            if label == "preferences:after_backup":
                raise OSError("interrupted save")
        with pytest.raises(OSError):
            store.replace_fixture("settings", prior, replace(prior, revision=1, theme="light"), checkpoint=fail)
        def interrupt(label):
            if label == point:
                raise OSError("interrupted recovery")
        with pytest.raises(OSError):
            store.reconcile_fixture("settings", confirm=lambda _: True, checkpoint=interrupt)
        with IsolatedPreferencesStorage._attach_fixture(store._fixture_locator()) as again:
            assert again.reconcile_fixture("settings", confirm=lambda _: True).state == "ABORTED"
            assert again.settings() == prior
            assert len(tuple(again._root.glob("settings-aborted-*.json"))) == 2


@pytest.mark.parametrize("mode", ["journal", "backup", "current"])
def test_validly_encoded_but_wrong_evidence_is_not_recovered(mode):
    with IsolatedPreferencesStorage(SettingsSnapshot()) as store:
        prior = store.settings()
        store.replace_settings(prior, replace(prior, revision=1, theme="light"))
        if mode == "journal":
            next(store._root.glob("settings-journal-*-PREPARING.json")).unlink()
        elif mode == "backup":
            (store._root / "settings-backup-0.json").write_bytes(
                encode_preferences("settings", replace(prior, theme="system")))
        else:
            (store._root / "settings.json").write_bytes(
                encode_preferences("settings", replace(prior, revision=1, theme="system")))
        with IsolatedPreferencesStorage._attach_fixture(store._fixture_locator()) as again:
            with pytest.raises(ValueError):
                again.inspect_recovery_fixture("settings")
            assert again.favorites().revision == 0


def test_recovery_confirmation_cannot_ignore_changed_stage():
    with IsolatedPreferencesStorage(SettingsSnapshot()) as store:
        prior = store.settings()
        def fail(label):
            if label == "preferences:after_stage":
                raise OSError("interrupted save")
        with pytest.raises(OSError):
            store.replace_fixture("settings", prior, replace(prior, revision=1, theme="light"), checkpoint=fail)
        def mutate(_):
            next(store._root.glob("settings-*.tmp")).write_bytes(
                encode_preferences("settings", replace(prior, revision=1, theme="system")))
            return True
        with pytest.raises(ValueError):
            store.reconcile_fixture("settings", confirm=mutate)
        assert decode_preferences("settings", (store._root / "settings.json").read_bytes()) == prior
