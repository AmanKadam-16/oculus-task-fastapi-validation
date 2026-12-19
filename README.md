# FastAPI Input Validation & Endpoint Tests

Starter repository for the **Oculus** agent-assisted coding interview task.

## Problem Statement

The `POST /tasks` endpoint in `app.py` currently accepts an unvalidated `dict` payload. Upgrade it with strict Pydantic request validation and comprehensive `pytest` coverage:

1. **Title validation:** Required string, trimmed of leading/trailing whitespace, non-empty (reject empty or whitespace-only titles), max 120 characters.
2. **Priority validation:** Required integer strictly between `1` and `5` inclusive. Reject out-of-range values, booleans (`true`/`false`), floats, and numeric strings (e.g., `"3"`).
3. **Tags validation:** Optional list of non-empty trimmed strings (default `[]`), max 5 tags per task, reject blank tags.
4. **Strict payload contract:** Reject unexpected extra fields with HTTP `422`.
5. **Testing:** Expand `test_app.py` with targeted tests covering valid payloads, boundary values, and invalid/malformed edge cases.

## Quick Setup

```bash
python -m venv .venv
# macOS / Linux:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1

pip install -r requirements.txt
pytest -v
```

## Launch With Oculus Bridge

**macOS / Linux / Git Bash**
```bash
./interview.sh <session_id> agy
# Or watch mode for GUI IDEs (Cursor, VS Code, Antigravity IDE):
./interview.sh <session_id> --watch
```

**Windows (cmd / PowerShell)**
```cmd
interview.cmd <session_id> agy
REM Or watch mode for GUI IDEs:
interview.cmd <session_id> --watch
```

Set `INTERVIEW_API_URL` if your Oculus server is not running on `http://127.0.0.1:8080`.
