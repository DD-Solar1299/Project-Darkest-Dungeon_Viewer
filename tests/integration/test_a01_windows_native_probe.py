"""Independent A01 NTFS observations, never a production write or recovery adapter.

Only pytest-created temporary fixtures. No original paths, ACL changes,
elevation, external links, volume filling, or system configuration changes.
"""
import ctypes as C
from ctypes import wintypes as W
from contextlib import contextmanager, closing
from hashlib import sha256
import os
import sqlite3
import stat
import subprocess
import sys
from time import monotonic, sleep

import pytest

pytestmark = pytest.mark.skipif(sys.platform != "win32", reason="A01 requires native Windows")

READ = 0x80000000
SHARE_READ = 1
SHARE_ALL = 7
OPEN_EXISTING = 3
BACKUP_SEMANTICS = 0x02000000
OPEN_REPARSE_POINT = 0x00200000
INVALID_HANDLE = C.c_void_p(-1).value


def _api():
    k = C.WinDLL("kernel32", use_last_error=True)
    k.CreateFileW.argtypes = [W.LPCWSTR, W.DWORD, W.DWORD, W.LPVOID, W.DWORD, W.DWORD, W.HANDLE]
    k.CreateFileW.restype = W.HANDLE
    k.CloseHandle.argtypes = [W.HANDLE]
    k.CloseHandle.restype = W.BOOL
    k.GetVolumePathNameW.argtypes = [W.LPCWSTR, W.LPWSTR, W.DWORD]
    k.GetVolumePathNameW.restype = W.BOOL
    k.GetVolumeInformationW.argtypes = [W.LPCWSTR, W.LPWSTR, W.DWORD, C.POINTER(W.DWORD),
        C.POINTER(W.DWORD), C.POINTER(W.DWORD), W.LPWSTR, W.DWORD]
    k.GetVolumeInformationW.restype = W.BOOL
    return k


@pytest.fixture
def ntfs_root(tmp_path):
    k = _api()
    volume = C.create_unicode_buffer(32768)
    fs = C.create_unicode_buffer(64)
    if not k.GetVolumePathNameW(str(tmp_path), volume, len(volume)):
        pytest.skip(f"volume identity unavailable: {C.get_last_error()}")
    if not k.GetVolumeInformationW(volume.value, None, 0, None, None, None, fs, len(fs)):
        pytest.skip(f"filesystem type unavailable: {C.get_last_error()}")
    if fs.value.upper() != "NTFS":
        pytest.skip("A01 fixture is not NTFS")
    return tmp_path


def _hash(path):
    return sha256(path.read_bytes()).hexdigest()


class _FileInfo(C.Structure):
    _fields_ = [
        ("attributes", W.DWORD), ("creation", W.FILETIME),
        ("access", W.FILETIME), ("write", W.FILETIME),
        ("volume_serial", W.DWORD), ("size_hi", W.DWORD), ("size_lo", W.DWORD),
        ("links", W.DWORD), ("index_hi", W.DWORD), ("index_lo", W.DWORD),
    ]


@contextmanager
def _handle(path, *, access=READ, share=SHARE_ALL, directory=False, nofollow=False):
    k = _api()
    flags = (BACKUP_SEMANTICS if directory else 0) | (OPEN_REPARSE_POINT if nofollow else 0)
    h = k.CreateFileW(str(path), access, share, None, OPEN_EXISTING, flags, None)
    if h == INVALID_HANDLE or h is None:
        raise C.WinError(C.get_last_error())
    try:
        yield k, h
    finally:
        if not k.CloseHandle(h):
            raise C.WinError(C.get_last_error())


def _identity(k, h):
    k.GetFileInformationByHandle.argtypes = [W.HANDLE, C.POINTER(_FileInfo)]
    k.GetFileInformationByHandle.restype = W.BOOL
    info = _FileInfo()
    if not k.GetFileInformationByHandle(h, C.byref(info)):
        raise C.WinError(C.get_last_error())
    return (info.volume_serial, info.index_hi, info.index_lo), info.links


def test_ntfs_hardlink_identity_and_protected_fixture(ntfs_root):
    protected = ntfs_root / "protected.txt"
    alias = ntfs_root / "alias.txt"
    protected.write_bytes(b"synthetic protected bytes")
    before = _hash(protected)
    try:
        os.link(protected, alias)
    except OSError as e:
        if e.winerror in (5, 50, 1314):
            assert _hash(protected) == before
            pytest.skip(f"hardlink creation unavailable: winerror={e.winerror}")
        raise
    try:
        with _handle(protected) as (k, h), _handle(alias) as (ak, ah):
            original_id, links = _identity(k, h)
            alias_id, alias_links = _identity(ak, ah)
            assert original_id == alias_id and links >= 2 and alias_links >= 2
        assert _hash(alias) == before
    finally:
        alias.unlink()
    assert _hash(protected) == before


def test_ntfs_symlink_reparse_observation(ntfs_root):
    protected = ntfs_root / "protected-dir"
    protected.mkdir()
    sentinel = protected / "sentinel.txt"
    sentinel.write_bytes(b"synthetic read only sentinel")
    before = _hash(sentinel)
    link = ntfs_root / "alias-dir"
    try:
        link.symlink_to(protected, target_is_directory=True)
    except OSError as e:
        if e.winerror in (5, 50, 1314):
            assert _hash(sentinel) == before
            pytest.skip(f"symlink creation unavailable: winerror={e.winerror}")
        raise
    try:
        observed = link.lstat()
        assert observed.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT
        assert link.is_symlink()
        with _handle(protected, access=0, directory=True) as (k, h), _handle(link, access=0, directory=True) as (ak, ah):
            assert _identity(k, h)[0] == _identity(ak, ah)[0]
        assert _hash(link / "sentinel.txt") == before
    finally:
        # Remove only the link, never recursively traverse its target.
        link.unlink()
    assert _hash(sentinel) == before


def test_ntfs_held_parent_identity_after_path_replacement(ntfs_root):
    parent = ntfs_root / "parent"
    moved = ntfs_root / "moved"
    parent.mkdir()
    sentinel = parent / "sentinel.txt"
    sentinel.write_bytes(b"synthetic old parent")
    before = _hash(sentinel)
    with _handle(parent, access=0, directory=True) as (k, h):
        held = _identity(k, h)[0]
        try:
            parent.rename(moved)
        except OSError as e:
            if e.winerror in (5, 32, 33):
                assert _identity(k, h)[0] == held and _hash(sentinel) == before
                pytest.skip(f"held directory rename denied: winerror={e.winerror}; replacement identity not observed")
            raise
        parent.mkdir()
        (parent / "sentinel.txt").write_bytes(b"synthetic new parent")
        with _handle(parent, access=0, directory=True) as (nk, nh):
            assert _identity(k, h)[0] == held
            assert _identity(nk, nh)[0] != held
        assert _hash(moved / "sentinel.txt") == before
        assert _hash(parent / "sentinel.txt") != before
    assert _hash(moved / "sentinel.txt") == before


def test_ntfs_share_denied_replace_then_release_control(ntfs_root):
    pointer = ntfs_root / "pointer.txt"
    staged = ntfs_root / "candidate.txt"
    pointer.write_bytes(b"old revision")
    staged.write_bytes(b"new revision")
    old, new = _hash(pointer), _hash(staged)
    with _handle(pointer, share=SHARE_READ) as (k, h):
        identity = _identity(k, h)[0]
        with pytest.raises(OSError) as exc:
            os.replace(staged, pointer)
        assert exc.value.winerror in (5, 32, 33)
        assert _identity(k, h)[0] == identity
        assert _hash(pointer) == old and _hash(staged) == new
    os.replace(staged, pointer)
    assert _hash(pointer) == new and not staged.exists()


_LOCK_CHILD = """
import errno, msvcrt, sys
with open(sys.argv[1], "r+b", buffering=0) as f:
    f.seek(0)
    try:
        msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
    except OSError as e:
        if e.errno in (errno.EACCES, errno.EAGAIN, errno.EDEADLK):
            sys.exit(23)
        raise
    try:
        sys.exit(0)
    finally:
        f.seek(0)
        msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)
"""


def test_ntfs_cross_process_byte_lock_and_release(ntfs_root):
    import msvcrt
    lock = ntfs_root / "lock.bin"
    lock.write_bytes(b"\x00")
    before = _hash(lock)

    def child():
        p = subprocess.run([sys.executable, "-c", _LOCK_CHILD, str(lock)],
                           capture_output=True, timeout=15, check=False)
        return p.returncode

    assert child() == 0
    with lock.open("r+b", buffering=0) as f:
        f.seek(0)
        msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        try:
            assert child() == 23
        finally:
            f.seek(0)
            msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)
    assert child() == 0
    assert _hash(lock) == before


def test_ntfs_junction_target_and_link_have_distinct_handle_identity(ntfs_root):
    import _winapi
    protected = ntfs_root / "protected-junction-target"
    protected.mkdir()
    sentinel = protected / "sentinel.txt"
    sentinel.write_bytes(b"synthetic protected junction bytes")
    before = _hash(sentinel)
    link = ntfs_root / "junction"
    create = getattr(_winapi, "CreateJunction", None)
    if create is None:
        pytest.skip("CPython Windows junction fixture helper unavailable")
    try:
        create(str(protected), str(link))
    except OSError as e:
        if e.winerror in (5, 50, 1314):
            assert not os.path.lexists(link)
            assert _hash(sentinel) == before
            pytest.skip(f"junction creation unavailable: winerror={e.winerror}")
        raise
    try:
        assert os.path.isjunction(link)
        assert link.lstat().st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT
        with _handle(protected, access=0, directory=True) as (k, h), \
             _handle(link, access=0, directory=True) as (fk, fh), \
             _handle(link, access=0, directory=True, nofollow=True) as (lk, lh):
            original = _identity(k, h)[0]
            followed = _identity(fk, fh)[0]
            junction = _identity(lk, lh)[0]
            assert original == followed and junction != original
        assert _hash(link / "sentinel.txt") == before
    finally:
        # Remove the directory junction itself, never its target tree.
        os.rmdir(link)
    assert not os.path.lexists(link) and _hash(sentinel) == before


@contextmanager
def _ready_child(script, args, ready):
    """Bounded handshake; kill only the exact child created by this probe."""
    proc = subprocess.Popen([sys.executable, "-c", script, *map(str, args)],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        until = monotonic() + 15
        while not ready.exists():
            assert proc.poll() is None, f"fixture child exited before ready: {proc.returncode}"
            if monotonic() >= until:
                pytest.fail("fixture child readiness timeout")
            sleep(.025)
        assert proc.poll() is None
        yield proc
    finally:
        if proc.poll() is None:
            proc.kill()
        proc.wait(timeout=15)


_LOCK_HOLDER = """
import msvcrt, sys, time
from pathlib import Path
with open(sys.argv[1], "r+b", buffering=0) as f:
    f.seek(0)
    msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
    Path(sys.argv[2]).touch(exist_ok=False)
    time.sleep(60)
"""


def test_ntfs_lock_is_released_after_exact_holder_termination(ntfs_root):
    lock = ntfs_root / "holder-lock.bin"
    ready = ntfs_root / "holder-ready"
    lock.write_bytes(b"\x00")
    before = _hash(lock)

    def contender():
        return subprocess.run([sys.executable, "-c", _LOCK_CHILD, str(lock)],
                              capture_output=True, timeout=15, check=False).returncode

    assert contender() == 0
    with _ready_child(_LOCK_HOLDER, (lock, ready), ready) as proc:
        assert contender() == 23
        proc.kill()
        assert proc.wait(timeout=15) != 0
    assert contender() == 0
    assert _hash(lock) == before


_SQLITE_INTERRUPTED = """
import sqlite3, sys, time
from pathlib import Path
db = sqlite3.connect(sys.argv[1], timeout=5)
db.execute("BEGIN IMMEDIATE")
db.execute("UPDATE derived_index SET revision=2 WHERE id=1")
Path(sys.argv[2]).touch(exist_ok=False)
time.sleep(60)
db.commit()
db.close()
"""


def test_ntfs_interrupted_index_writer_preserves_committed_snapshot(ntfs_root):
    # Independent miniature: pointer already published, derived index stale.
    # Not the product recovery implementation and not a power-loss simulation.
    old = ntfs_root / "revision-1.bin"
    current = ntfs_root / "revision-2.bin"
    pointer = ntfs_root / "current.txt"
    db = ntfs_root / "derived.sqlite"
    ready = ntfs_root / "index-ready"
    old.write_bytes(b"previous normal snapshot")
    current.write_bytes(b"committed new snapshot")
    pointer.write_bytes(b"2")
    before = {p.name: _hash(p) for p in (old, current, pointer)}
    with closing(sqlite3.connect(db, timeout=5)) as conn:
        assert conn.execute("PRAGMA journal_mode=WAL").fetchone()[0].lower() == "wal"
        conn.execute("CREATE TABLE derived_index (id INTEGER PRIMARY KEY, revision INTEGER)")
        conn.execute("INSERT INTO derived_index VALUES (1, 1)")
        conn.commit()

    def revision():
        with closing(sqlite3.connect(db, timeout=5)) as reader:
            return reader.execute("SELECT revision FROM derived_index WHERE id=1").fetchone()[0]

    with _ready_child(_SQLITE_INTERRUPTED, (db, ready), ready) as proc:
        assert revision() == 1
        assert {p.name: _hash(p) for p in (old, current, pointer)} == before
        proc.kill()
        assert proc.wait(timeout=15) != 0
    assert revision() == 1
    assert {p.name: _hash(p) for p in (old, current, pointer)} == before
    # Explicit fixture reconciliation; no replay of the snapshot publication.
    assert pointer.read_bytes() == b"2" and _hash(current) == before[current.name]
    for _ in range(2):
        with closing(sqlite3.connect(db, timeout=5)) as conn:
            conn.execute("UPDATE derived_index SET revision=2 WHERE id=1")
            conn.commit()
        assert revision() == 2
        assert {p.name: _hash(p) for p in (old, current, pointer)} == before
