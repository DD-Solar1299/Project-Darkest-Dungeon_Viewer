# ENV-08 — Windows development setup

Approved target: Python 3.14.10 x64, PySide6 6.11.3, pytest 9.2.0. Exact versions selected, not installed or verified. If unavailable, stop and report. setuptools build range provisional; transitive lock pending resolution. Ruff and PyInstaller deferred. Legacy backend remains at root until migration; temporary pytest paths support both layouts.

```powershell
py -3.14 -c "import sys; assert sys.version_info[:3] == (3,14,10), sys.version"
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -c "import sys, PySide6, sqlite3, dd_viewer; print(sys.version, PySide6.__version__, sqlite3.sqlite_version)"
.\.venv\Scripts\python.exe -m pytest -q
```

Stop on failure. Capture resolved dependencies after successful installation; review before committing Windows lock. ENV-12 Qt smoke and packaging pending. No original data needed. No CI run or main merge. Package marker is not a working app.
