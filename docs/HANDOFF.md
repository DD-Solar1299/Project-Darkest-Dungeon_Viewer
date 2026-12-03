# Current handoff

2026-12-03 — ENV-09 rules drafted on chore/sdd-v1-environment, base main c41a9ad. ENV-06/07 approved. ENV-08 config committed; user reports Codex downloading repository, installation unverified. ENV-09 AGENTS.md added; approval pending. No source migration or CI run. Next ENV-10 after approval; ENV-08 verification can proceed separately.

Task handoff template: Task ID / approved source + version / AC / branch + base + head / changed paths / commands + results / blockers / next action. Obtain current head with git rev-parse HEAD; do not treat this historical note as live state.

2026-12-03 — ENV-09 approved by user; Codex verification prompt supplied, results pending. ENV-10 CI workflow and policy added; no run, approval pending. ENV-08 install pending. Next ENV-11 after review.

2026-12-03 — ENV-08 locally verified using docs/architecture/ENV-08-SETUP.md at d46445b on chore/sdd-v1-environment (main base c41a9ad). Windows x64 .venv uses Python 3.14.10, PySide6 6.11.3, pytest 9.2.0 and SQLite 3.50.4. requirements.txt editable install and pip check passed. Imports of PySide6, sqlite3 and dd_viewer passed. python -m pytest -q: 9 passed. requirements-windows.lock records resolved development dependencies and passed a clean-resolution pip dry run. Lock and handoff are local review items. Isolated setuptools build range remains provisional as specified. Next: review the Windows lock before commit.

2026-12-03 — ENV-08 completed locally on chore/sdd-v1-environment from d46445b (main base c41a9ad), using the Windows x64 versions approved in ENV-08-SETUP.md. Recreated .venv in the permanent Desktop checkout. Fresh install from requirements-windows.lock matched all 10 dependency pins; pip check and import checks passed. Python 3.14.10 x64, PySide6 6.11.3, pytest 9.2.0, SQLite 3.50.4. python -m pytest -q: 9 passed. Changed paths: requirements-windows.lock, docs/architecture/ENV-08-SETUP.md, docs/HANDOFF.md. Isolated setuptools remains range-constrained. ENV-12 smoke and packaging remain separate.
