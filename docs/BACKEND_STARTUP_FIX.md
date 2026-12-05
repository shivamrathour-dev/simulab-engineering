# Backend Startup Fix — Technical Documentation

## Problem Summary

The initial Phase 0 implementation had an import path issue that prevented the backend from starting correctly from the repository root.

### Root Cause

- Backend package is located at `backend/app/`
- Internal imports use absolute imports: `from app.config import settings`
- Running `uvicorn app.main:app` from repository root failed because `app` was not on Python path
- Running `uvicorn backend.app.main:app` failed because internal imports expected top-level `app` package

## Solution

Use uvicorn's `--app-dir` parameter to set the Python module search path to the `backend/` directory.

**Correct command (from repository root):**
```powershell
python -m uvicorn app.main:app --app-dir backend --reload
```

This command:
1. Sets the module search path to `backend/`
2. Makes `app` package importable as a top-level module
3. Preserves all internal `from app.X import Y` imports
4. Works consistently from the repository root

## Verification

### 1. Import Path Test

```python
# From repository root
import sys
sys.path.insert(0, 'backend')
from app.main import app  # Works!
```

### 2. Health Endpoint Test

```bash
# Start server
python -m uvicorn app.main:app --app-dir backend --reload

# Test endpoint
curl http://127.0.0.1:8000/health
# Returns: {"status":"healthy","version":"0.1.0"}
```

### 3. Automated Tests

All existing tests pass with no changes required:
```powershell
cd tests
python -m pytest -v
# 3 passed
```

## Implementation Details

### No Code Changes Required

The backend code structure remains unchanged:
- ✅ `backend/app/main.py` still uses `from app.config import settings`
- ✅ `backend/app/api/simulation.py` still uses `from fastapi import APIRouter`
- ✅ All internal imports remain absolute (`app.X.Y`)

### Documentation Updates

Updated files:
- ✅ `README.md` — Quickstart commands
- ✅ `docs/development.md` — Development workflow
- ✅ `PHASE0_COMPLETE.md` — Phase 0 reference commands

### Test Scripts Added

- ✅ `backend/test_startup.py` — Validates imports and health endpoint
- ✅ `test_backend_from_root.py` — Validates startup from repository root

## Windows PowerShell Commands

### Start Backend (Development Mode)
```powershell
# From repository root
python -m uvicorn app.main:app --app-dir backend --reload
```

### Start Backend (Production Mode)
```powershell
# From repository root
python -m uvicorn app.main:app --app-dir backend --host 0.0.0.0 --port 8000
```

### Run Tests
```powershell
# From repository root
cd tests
python -m pytest -v

# Or from backend directory
cd backend
.\.venv\Scripts\Activate.ps1
pytest -v
```

### Check Linting and Types
```powershell
cd backend
.\.venv\Scripts\Activate.ps1
ruff check .
mypy simulation_engine/ app/
```

## Alternative Approaches Considered

### 1. ❌ Change import style to relative imports
**Rejected:** Would require changing every file; breaks IDE autocomplete

### 2. ❌ Move backend files to repository root
**Rejected:** Would pollute root directory; against project structure design

### 3. ❌ Add `backend/` to PYTHONPATH environment variable
**Rejected:** Requires environment configuration; not portable

### 4. ✅ Use `--app-dir` flag (chosen solution)
**Selected:** Clean, portable, requires no code changes

## Testing Checklist

Before deploying or committing backend changes, verify:

- [ ] `python -m uvicorn app.main:app --app-dir backend` starts without errors
- [ ] `curl http://127.0.0.1:8000/health` returns 200 with correct JSON
- [ ] `curl http://127.0.0.1:8000/` returns 200 with version info
- [ ] `curl http://127.0.0.1:8000/docs` shows Swagger UI
- [ ] `pytest -v` from `tests/` directory passes all tests
- [ ] No import errors in any module

## Known Limitations

### TestClient vs Real Server

- `FastAPI TestClient` works without `--app-dir` by manipulating `sys.path`
- Real uvicorn server requires explicit `--app-dir` flag
- Both approaches are valid and tested

### Virtual Environment

The startup command does **not** require activating the virtual environment if you use the full path:
```powershell
# Option 1: Activate venv first (traditional)
cd backend
.\.venv\Scripts\Activate.ps1
cd ..
python -m uvicorn app.main:app --app-dir backend --reload

# Option 2: Use venv python directly (no activation needed)
.\backend\.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --reload
```

Both work identically.

## Future Considerations

If the backend grows significantly, consider:

1. Creating a proper Python package with `setup.py` or `pyproject.toml`
2. Installing backend as editable package: `pip install -e backend/`
3. Using namespace packages for better organization

For now, `--app-dir` is the simplest and most maintainable solution.

## References

- [Uvicorn Documentation](https://www.uvicorn.org/)
- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/manually/)
- [Python Import System](https://docs.python.org/3/reference/import.html)

---

**Status:** ✅ Fixed and Verified  
**Date:** January 27, 2025  
**Tested On:** Windows 11, Python 3.14.6, PowerShell
