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
