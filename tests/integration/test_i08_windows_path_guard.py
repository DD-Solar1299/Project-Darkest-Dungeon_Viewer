"""I08 candidate adapter integration, isolated temporary NTFS fixtures only."""
import os
import subprocess
import sys

import pytest

from dd_viewer.backend.workspace.windows_path_guard import (
    PathSafetyError, guard_existing, observe_root, _relative_parts,
)

WINDOWS = pytest.mark.skipif(sys.platform != "win32", reason="native Windows guard")


def test_guard_rejects_raw_unsafe_names_without_opening_paths():
    for name in ("../leaf", "a/../leaf", "/root", "C:/root", r"a\b",
                 "a//b", "a/NUL.txt", "COM¹.txt", "foo:stream", "x. ", "a/./b"):
        with pytest.raises(PathSafetyError):
            _relative_parts(name)
    for name in (r"\\server\share", r"\\?\C:\root", r"\\.\C:\root", "C:\\",
                 r"C:\root\..\other", r"C:relative", r"C:\root\\child", r"C:\root\NUL"):
        with pytest.raises(PathSafetyError, match="local_drive_path|required|unsafe_relative_path"):
            observe_root(name)


@pytest.fixture
def roots(tmp_path):
    # No real game, save or user path. Create before holding handles.
    managed = tmp_path / "managed"
    protected = tmp_path / "protected"
    (managed / "middle").mkdir(parents=True)
    protected.mkdir()
    (managed / "middle" / "leaf.txt").write_bytes(b"managed fixture")
    (protected / "leaf.txt").write_bytes(b"protected fixture")
    return managed, protected


@WINDOWS
def test_existing_guard_holds_chain_and_requires_exact_observation(roots):
    managed, protected = roots
    root, source = observe_root(str(managed)), observe_root(str(protected))
    with guard_existing(root, "middle/leaf.txt", protected=(source,)) as held:
        observed = held.verify()
        assert not observed.write_allowed
        assert observed.components[:len(root.components)] == root.components
        assert observed.components[-1].links == 1
        assert not observed.components[-1].directory
    with pytest.raises(PathSafetyError, match="observation_closed"):
        held.verify()
    with guard_existing(root, "middle/leaf.txt", protected=(source,), expected=observed) as second:
        assert second.verify() == observed
    assert (managed / "middle" / "leaf.txt").read_bytes() == b"managed fixture"
    assert (protected / "leaf.txt").read_bytes() == b"protected fixture"


@WINDOWS
def test_existing_guard_rejects_changed_leaf_and_changed_root(roots):
    managed, protected = roots
    root, source = observe_root(str(managed)), observe_root(str(protected))
    with guard_existing(root, "middle/leaf.txt", protected=(source,)) as held:
        observed = held.observation
    leaf = managed / "middle" / "leaf.txt"
    leaf.rename(leaf.with_name("previous.txt"))
    leaf.write_bytes(b"replacement fixture")
    with pytest.raises(PathSafetyError, match="path_observation_changed"):
        with guard_existing(root, "middle/leaf.txt", protected=(source,), expected=observed):
            pytest.fail("stale file accepted")
    old = managed.with_name("previous-managed")
    managed.rename(old)
    (managed / "middle").mkdir(parents=True)
    (managed / "middle" / "leaf.txt").write_bytes(b"new root fixture")
    with pytest.raises(PathSafetyError, match="workspace_root_changed"):
        with guard_existing(root, "middle/leaf.txt", protected=(source,)):
            pytest.fail("stale root accepted")
    assert (old / "middle" / "previous.txt").read_bytes() == b"managed fixture"


@WINDOWS
def test_existing_guard_rejects_overlap_and_missing_protected_inventory(roots):
    managed, protected = roots
    root = observe_root(str(managed))
    child = observe_root(str(managed / "middle"))
    parent = observe_root(str(managed.parent))
    for source in (root, child, parent):
        with pytest.raises(PathSafetyError, match="protected_root_overlap"):
            with guard_existing(root, "middle/leaf.txt", protected=(source,)):
                pytest.fail("overlapping protection accepted")
    with pytest.raises(PathSafetyError, match="protected_root_inventory_required"):
        with guard_existing(root, "middle/leaf.txt", protected=()):
            pytest.fail("empty protection accepted")
    assert (protected / "leaf.txt").read_bytes() == b"protected fixture"


@WINDOWS
def test_existing_guard_rejects_hardlink_to_protected_leaf(roots):
    managed, protected = roots
    root, source = observe_root(str(managed)), observe_root(str(protected))
    alias = managed / "middle" / "alias.txt"
    try:
        os.link(protected / "leaf.txt", alias)
    except OSError as e:
        if e.winerror in (5, 50, 1314):
            pytest.skip(f"hardlink fixture unavailable: {e.winerror}")
        raise
    try:
        with pytest.raises(PathSafetyError, match="aliased_file"):
            with guard_existing(root, "middle/alias.txt", protected=(source,)):
                pytest.fail("hardlink accepted")
    finally:
        alias.unlink()
    assert (protected / "leaf.txt").read_bytes() == b"protected fixture"


@WINDOWS
def test_existing_guard_rejects_intermediate_junction(roots):
    import _winapi
    managed, protected = roots
    root, source = observe_root(str(managed)), observe_root(str(protected))
    alias = managed / "redirect"
    create = getattr(_winapi, "CreateJunction", None)
    if create is None:
        pytest.skip("junction fixture helper unavailable")
    try:
        create(str(protected), str(alias))
    except OSError as e:
        if e.winerror in (5, 50, 1314):
            pytest.skip(f"junction fixture unavailable: {e.winerror}")
        raise
    try:
        with pytest.raises(PathSafetyError, match="reparse_point"):
            with guard_existing(root, "redirect/leaf.txt", protected=(source,)):
                pytest.fail("intermediate junction accepted")
    finally:
        os.rmdir(alias)
    assert (protected / "leaf.txt").read_bytes() == b"protected fixture"


_RENAME = """
import sys
from pathlib import Path
try:
    Path(sys.argv[1]).rename(Path(sys.argv[2]))
except OSError as e:
    if e.winerror in (5, 32, 33):
        sys.exit(23)
    raise
"""


@WINDOWS
def test_guard_denies_intermediate_rename_until_handles_released(roots):
    managed, protected = roots
    root, source = observe_root(str(managed)), observe_root(str(protected))
    middle = managed / "middle"
    moved = managed / "moved"

    def rename():
        return subprocess.run([sys.executable, "-c", _RENAME, str(middle), str(moved)],
                              capture_output=True, timeout=15, check=False).returncode

    with guard_existing(root, "middle/leaf.txt", protected=(source,)) as held:
        assert rename() == 23
        assert middle.exists() and not moved.exists()
        held.verify()
    assert rename() == 0
    assert (moved / "leaf.txt").read_bytes() == b"managed fixture"
    assert (protected / "leaf.txt").read_bytes() == b"protected fixture"


@WINDOWS
def test_guard_fails_closed_on_missing_path_and_changed_protected_root(roots):
    managed, protected = roots
    root, source = observe_root(str(managed)), observe_root(str(protected))
    with pytest.raises(PathSafetyError, match="handle_open_failed"):
        with guard_existing(root, "missing.txt", protected=(source,)):
            pytest.fail("missing target accepted")
    protected.rename(protected.with_name("previous-protected"))
    protected.mkdir()
    with pytest.raises(PathSafetyError, match="protected_root_changed"):
        with guard_existing(root, "middle/leaf.txt", protected=(source,)):
            pytest.fail("changed protected root accepted")
    assert (managed / "middle" / "leaf.txt").read_bytes() == b"managed fixture"
    assert (protected.with_name("previous-protected") / "leaf.txt").read_bytes() == b"protected fixture"
