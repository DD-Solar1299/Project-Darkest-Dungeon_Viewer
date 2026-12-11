# ENV-10 — CI policy (approved)

Windows x64 PR checks for main and environment integration branch; manual dispatch configured. No push trigger; path filters exclude unrelated paths, but cumulative PR diffs may trigger docs-only commits. Concurrency cancels superseded runs; read-only token; 15-minute timeout. Install requirements-windows.lock, fail on pip check error, verify imports/versions, compile, pytest, actual offscreen entrypoint smoke and wheel build.

CI run 47119387217, tested head 936775531dbfef56f1720684f8e1335adab07042: SUCCESS; 9 tests passed (0.04s), pip check, imports, compile, python -m dd_viewer --smoke and wheel build passed.

Final closeout revision requires fresh CI before merge. Existing tests include stubs, not feature acceptance. Legacy backend not packaged; no EXE, release or artifact upload. Isolated setuptools range and action SHA pins remain provisional. Manual dispatch may require workflow on default branch. Do not make path-filtered workflow an unconditional required check without handling skipped runs.

## 2026-12-11 — Alpha/Beta cross-platform audit and CI extension candidate

User-approved product direction: [PROJ-001](https://app.notion.com/p/418c68f5db4c810dbca5c3b173f626c7). Windows x64 remains the current verified development target; macOS arm64/x64 and Linux x64 (Ubuntu first) are target candidates for Alpha V1. Beta V3 inherits the platform contracts and adds migration/regression and new-feature acceptance. SteamOS/Deck additional real-device validation, other distributions later. No exact minimum OS or product support certification yet. Existing V1 freeze/change control, V2/V3 Tasks NO-GO and safety/rights gates remain.

Audit basis: main `81e21c07e6b7ed2a9e4f441281ff7e138d186443`; read-only source inspection and public upstream documentation, NOT runtime tests. PR #66 head `5286f04` inspected separately; PR #66/#87 and integration PR #88 changed-file lists inspected, #88 includes existing CI file. No modifications to their files or branches.

| Existing owner / evidence | Observation | Candidate acceptance work |
| --- | --- | --- |
| ENV-08/10/12: pyproject.toml, requirements-windows.lock, .github/workflows/ci.yml | Python 3.14.10 in CI, PySide6 6.11.3, pytest 9.2.0; Windows x64 lock and runner only | Resolve exact pins on each host; no silent substitution; record architecture, Python, Qt, SQLite, libc/runtime, resolved dependency lock and errors. |
| I01: src/dd_viewer/backend/discovery/sources.py | pathlib and explicit Steam VDF/ACF roots reusable; executable observations only Darkest.exe/_windows; no automatic unrestricted search | Real native Mac bundle/Linux data root and Proton/Flatpak candidates, manual roots, missing/inaccessible diagnostics, game build and source identity; no guessed paths or scope escalation. |
| S01: src/dd_viewer/backend/io_readonly.py, shared/models/file_ref.py | Explicit absolute path; lstat link/reparse/hardlink checks and fstat comparison; not native TOCTOU proof | Test case-sensitive and insensitive volumes, Unicode normalization aliases, links, hardlinks, parent replacement, inaccessible sources, approved-root identity. Keep original RO. |
| I08: backend/workspace/acquisition.py and transaction.py | casefold collision rules; transaction store volatile only | Distinguish exact physical identity and intentional portable export-name collision policy. Do not weaken protection or conflate memory commit with durable storage. |
| I08 native candidate: PR66 windows_path_guard.py | Win32 CreateFileW, GetFileInformationByHandle, LockFileEx and canonical path checks; no mutation authority | POSIX candidate handle-relative traversal, no-follow checks and advisory lock protocol; prove source containment, lock equivalence for cooperating processes, failure/replace/fsync/restart behavior; no fallback to unsafe pathname writes. PR66/87 owners coordinate. |
| I11/bootstrap.py, backend/settings/session_storage.py | LOCALAPPDATA protected root only in bootstrap; settings registration volatile | Existing platform-owned application data/cache paths, protection and recovery; verify actual root, never silently redirect to originals. |
| A02/A03 | Qt startup smoke not actual WebEngine/Spine acceptance | GUI launch/display, WebEngine process/resource loading, WebGL, GPU/software fallback, input/font/HiDPI and actual animation. Never disable Chromium sandbox merely to pass CI. |
| scripts/verify_installed_wheel.py | OS-specific venv Python executable selection already present | Reuse wheel build/install outside checkout on all targets, validate installed resources and actual entrypoint. |
| I09/A05/A06 | Export review preview only; platform-specific actual game and save formats not established here | Safe publication, real mod recognition, native/proton Save path/data, explicit approval; no actual source writes in CI. |

### Runner candidate matrix (non-required until owner review)

- Existing Windows job stays unchanged.
- Ubuntu x64: `ubuntu-24.04`; macOS arm64: `macos-15`; macOS x64: `macos-15-intel`. Labels documented by [GitHub-hosted runners reference](https://docs.github.com/en/actions/reference/runners/github-hosted-runners); availability/quota and pinned Python artifacts still need execution. No all-distribution promise from this matrix.
- Keep exact approved Python 3.14.10, PySide6 6.11.3, pytest 9.2.0; first dependency resolution probe, then freeze resolved OS/architecture-specific locks. No new runtime dependency here.
- Jobs record OS/architecture and exact versions, pip check, compile, targeted tests and full pytest, Qt entrypoint smoke, wheel build and isolated wheel install. Linux Qt platform prerequisites/virtual display and macOS GUI/session differences must be explicit; tests requiring other platforms may only be skipped with reason and count, not hidden. Any failure remains FAIL; absence of runner is NOT_RUN.
- Initial offscreen smoke does not validate WebEngine/WebGL or physical devices. Real game/Workshop/Save fixtures remain opt-in, local, read-only; package signing/notarization, Linux packaging and real desktop UAT separate; no original assets or personal paths in CI.
- Candidate CI must be coordinated with PR88 shared CI owner; do not add parallel redundant jobs or required branch checks before approval. Existing approved Windows CI remains intact. See [Qt supported platforms](https://doc.qt.io/qtforpython-6.11/overviews/qtdoc-supported-platforms.html), [Qt WebEngine deployment](https://doc.qt.io/qt-6/qtwebengine-deploying.html), [DD1 Steam platform list](https://store.steampowered.com/app/262060/).

Status: scoped static audit complete; exact requirement/AC/TV mapping, full-source audit, platform adapter implementation, lock/CI changes, all macOS/Linux execution and release acceptance NOT_RUN. No runtime, CI, dependency, original data, or product gate change in this documentation-only candidate. Handoff: ENV/Integration owner reviews matrix and quota, Backend/Data owners review I01/I08/I09/I11 contracts, FE/technical owner reviews A02/A03/A05/A06, release owner verifies installation/real game. [WORK-AREA-001](https://app.notion.com/p/430c68f5db4c810b903df98dcce3d0ac) tracks coordination; receipt/approval not inferred.

### 2026-12-11 — Executed isolated platform probe and portable artifact direction

[Run 48723438273](https://github.com/DD-Solar1299/Project-Darkest-Dungeon_Viewer/actions/runs/48723438273), exact head `3f2016d1a9a2f9c9e1df54f92a92973a14643d58`, main base 81e21c0. Separate branch-only push workflow .github/workflows/cross-platform-probe.yml; existing Windows CI untouched. Python 3.14.10 / PySide6 and Qt 6.11.3 / pytest 9.2.0 verified on all three jobs. No product code or dependencies changed.

| Host | SQLite | Install / imports / compile / offscreen Qt / wheel build | Installed wheel E2E | Full pytest |
| --- | --- | --- | --- | --- |
| Ubuntu 24.04 x64 | 3.45.1 | PASS | PASS | 440 passed, 10 skipped, 19.23s |
| macOS 15.8.2 ARM64 | 3.50.4 | PASS | FAIL | NOT_RUN (prior step failed) |
| macOS 15.7.9 Intel | 3.50.4 | PASS | FAIL | NOT_RUN (prior step failed) |

Both Mac logs: installed model/contract and adapter imports PASS, synthetic registration fails at SourceService.apply_selected with ValueError("candidate stale or invalid"). Hypothesis: fixture TemporaryDirectory under /var/folders, macOS /var symlink ancestor rejected by io_readonly.checked_path; not yet reproduced with canonical temp root. Preserve unsafe link rejection; test trusted fixture path canonicalization and native explicit root registration separately, then rerun full tests. No real game, WebEngine, physical Export, product acceptance or OS-specific locks certified.

User-approved additional goal: portable output across supported Windows/macOS/Linux. Reuse I08/I09, serializer, manifest, report/export and settings/migration contracts. Compare same source bytes/build, rules, schema, selections and options; exact canonical file tree + SHA256 for deterministic game data, logical/semantic comparison for Office/PDF/ZIP metadata where exact bytes are not defined. Preserve original game format/bytes; normalize only explicitly defined generated formats. Separate host-local path/identity from portable relative references; reject ambiguous case/Unicode/reserved names, traversal, links and silent rename. Verify generated artifacts open/import/re-export on each target where supported; actual game acceptance separately. Same-version producer/consumer matrix for all supported OS pairs, including Windows and both Mac architectures; verify Beta migration and new outputs. Installer binaries and native game-specific modules are not assumed portable. No product write/Export gate change. Actual cross-OS output comparison NOT_RUN; physical export unavailable on main. Existing requirement Revision/AC/TV mapping and owner coordination remain pending.
