"""I11 restricted, private temporary app-only persistence experiment.

Each collection has independent CAS, immutable prior bytes and a current
envelope. No external paths or production bootstrap, no cross-process lock,
no implicit initialization, no uncertain retry. History and comic payloads
remain session-only; clearing history must not leave a hidden durable backup.
"""
from hashlib import sha256
import os
from pathlib import Path
import stat
from tempfile import TemporaryDirectory, gettempdir
from threading import Lock
from uuid import uuid4

from dd_viewer.backend.settings.preferences import SessionPreferencesStorage
from dd_viewer.backend.settings.preferences_codec import (
    KINDS, MAX_BYTES, encode_preferences, decode_preferences,
)
from dd_viewer.shared.models.preferences import SettingsSnapshot, FavoriteSnapshot
from dd_viewer.shared.models.build_library import BuildLibrary
from dd_viewer.shared.models.registered_hero_relations import RegisteredRelationLibrary

_MAX_GENERATIONS = 128


class IsolatedPreferencesStorage(SessionPreferencesStorage):
    """Existing preference service interface; deliberately not product storage."""

    def __init__(self, defaults):
        if type(defaults) is not SettingsSnapshot or defaults.revision != 0:
            raise ValueError("exact initial settings required")
        super().__init__(defaults)
        self._temporary = TemporaryDirectory(prefix="dd-i11-isolated-")
        self._root = Path(self._temporary.name)
        st = self._root.lstat()
        self._identity = (st.st_dev, st.st_ino)
        self._init_local()
        try:
            values = {"settings": defaults, "favorites": FavoriteSnapshot(),
                      "build_library": BuildLibrary(), "registered_relations": RegisteredRelationLibrary()}
            for kind, value in values.items():
                raw = encode_preferences(kind, value)
                self._write(self._current(kind), raw)
        except BaseException:
            self._temporary.cleanup()
            raise

    def _init_local(self):
        self._gate = Lock()
        self._closed = False

    def _fixture_locator(self):
        self._guard()
        return self._root, self._identity, self.defaults

    @classmethod
    def _attach_fixture(cls, locator):
        # Only a trusted fixture parent may hand off after the previous writer
        # is done. Native concurrent writers are NOT supported at this stage.
        root, identity, defaults = locator
        if (type(defaults) is not SettingsSnapshot or defaults.revision != 0
                or not isinstance(root, Path) or not root.is_absolute()
                or not root.name.startswith("dd-i11-isolated-")
                or root.parent.resolve(strict=True) != Path(gettempdir()).resolve(strict=True)):
            raise ValueError("invalid preference fixture locator")
        obj = cls.__new__(cls)
        SessionPreferencesStorage.__init__(obj, defaults)
        obj._root, obj._identity, obj._temporary = root, identity, None
        obj._init_local()
        obj._guard()
        # A damaged collection is reported when accessed, never initialized
        # as empty or used to prevent an independent healthy collection read.
        return obj

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

    def close(self):
        if not self._gate.acquire(blocking=False):
            raise RuntimeError("fixture busy")
        try:
            if not self._closed:
                self._closed = True
                if self._temporary is not None:
                    self._temporary.cleanup()
        finally:
            self._gate.release()

    def _guard(self):
        if self._closed:
            raise RuntimeError("fixture closed")
        st = self._root.lstat()
        if (not stat.S_ISDIR(st.st_mode) or getattr(st, "st_file_attributes", 0) & 0x400
                or (st.st_dev, st.st_ino) != self._identity):
            raise ValueError("preference root identity changed")

    def _current(self, kind):
        if kind not in KINDS:
            raise ValueError("unknown preference owner")
        return self._root / f"{kind}.json"

    def _read(self, path):
        self._guard()
        before = path.lstat()
        if (not stat.S_ISREG(before.st_mode) or before.st_nlink != 1
                or getattr(before, "st_file_attributes", 0) & 0x400
                or before.st_dev != self._identity[0] or not 0 < before.st_size <= MAX_BYTES):
            raise ValueError("unsafe preference artifact")
        with path.open("rb") as stream:
            st = os.fstat(stream.fileno())
            if (st.st_dev, st.st_ino, st.st_size) != (before.st_dev, before.st_ino, before.st_size):
                raise ValueError("preference artifact changed")
            raw = stream.read(MAX_BYTES + 1)
        after = path.lstat()
        if (len(raw) != before.st_size or (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns)
                != (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns)):
            raise ValueError("preference read changed")
        self._guard()
        return raw

    def _write(self, path, raw):
        self._guard()
        with path.open("xb") as stream:
            if stream.write(raw) != len(raw):
                raise OSError("short preference write")
            stream.flush()
            os.fsync(stream.fileno())
        if self._read(path) != raw:
            raise ValueError("preference readback mismatch")

    def _observed(self, kind, *, allowed=None, backup_pending=None):
        current = self._current(kind)
        temps = tuple(self._root.glob(f"{kind}-*.tmp"))
        if temps != (() if allowed is None else (allowed,)):
            raise ValueError("preference recovery required")
        raw = self._read(current)
        value = decode_preferences(kind, raw)
        if value.revision > _MAX_GENERATIONS:
            raise ValueError("preference generation limit")
        backups = {p.name for p in self._root.glob(f"{kind}-backup-*.json")}
        expected = {f"{kind}-backup-{i}.json" for i in range(value.revision)}
        if backup_pending is not None:
            expected.add(backup_pending.name)
        if backups != expected:
            raise ValueError("preference backup lineage changed")
        for i in range(value.revision):
            backup = decode_preferences(kind, self._read(self._root / f"{kind}-backup-{i}.json"))
            if backup.revision != i:
                raise ValueError("preference backup revision changed")
        return value, raw

    def _load(self, kind):
        if not self._gate.acquire(blocking=False):
            raise ValueError("preference fixture busy")
        try:
            return self._observed(kind)[0]
        finally:
            self._gate.release()

    def replace_fixture(self, kind, expected, updated, *, checkpoint=lambda _: None):
        if not self._gate.acquire(blocking=False):
            raise ValueError("preference fixture busy")
        try:
            prior, raw = self._observed(kind)
            if prior != expected or type(updated) is not KINDS[kind]:
                raise ValueError("stale or invalid preference collection")
            if updated.revision != prior.revision + 1 or updated.revision > _MAX_GENERATIONS:
                raise ValueError("exact next revision required")
            proposed = encode_preferences(kind, updated)
            temp = self._root / f"{kind}-{uuid4()}.tmp"
            backup = self._root / f"{kind}-backup-{prior.revision}.json"
            self._write(temp, proposed)
            checkpoint("preferences:after_stage")
            if self._observed(kind, allowed=temp) != (prior, raw):
                raise ValueError("preference context changed")
            self._write(backup, raw)
            checkpoint("preferences:after_backup")
            if (self._observed(kind, allowed=temp, backup_pending=backup) != (prior, raw)
                    or self._read(backup) != raw or self._read(temp) != proposed):
                raise ValueError("preference publication context changed")
            # Keep the stage as an uncertainty marker until readback completes.
            marker = self._root / f"{kind}-{uuid4()}.tmp"
            self._write(marker, proposed)
            os.replace(temp, self._current(kind))
            checkpoint("preferences:after_replace")
            if self._observed(kind, allowed=marker) != (updated, proposed):
                raise ValueError("preference publication mismatch")
            marker.unlink()
            if self._observed(kind) != (updated, proposed):
                raise ValueError("preference final readback mismatch")
        finally:
            self._gate.release()

    def settings(self):
        return self._load("settings")

    def replace_settings(self, expected, updated):
        self.replace_fixture("settings", expected, updated)

    def favorites(self):
        return self._load("favorites")

    def replace_favorites(self, expected, updated):
        self.replace_fixture("favorites", expected, updated)

    def build_library(self):
        return self._load("build_library")

    def replace_build_library(self, expected, updated):
        self.replace_fixture("build_library", expected, updated)

    def registered_relations(self):
        return self._load("registered_relations")

    def replace_registered_relations(self, expected, updated):
        self.replace_fixture("registered_relations", expected, updated)
