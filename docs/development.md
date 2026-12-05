# SimuLab Development Guide

## Development Environment

**Prerequisites:**
- Python 3.11 or 3.12
- Node.js 20 LTS or later
- PowerShell 7+
- Git

## Setup Instructions

See README.md for backend and frontend setup.

## Development Workflow

**Three-terminal workflow:**

Terminal 1 (Backend):
```powershell
cd backend
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

Terminal 2 (Frontend):
```powershell
cd frontend
npm run dev
```

Terminal 3 (Testing):
```powershell
cd backend
.\.venv\Scripts\Activate.ps1
pytest -v
```

## Code Quality Tools

**Backend:**
```powershell
# Linting
ruff check .
ruff check . --fix

# Type checking
mypy simulation_engine/ app/

# Testing
pytest -v
pytest --cov=simulation_engine --cov=app
```

**Frontend:**
```powershell
# Linting
npm run lint

# Type checking
npx tsc --noEmit
```

## Git Workflow

1. Create feature branch: `git checkout -b feature/my-feature`
2. Make changes and test
3. Stage files: `git add <files>`
4. Commit: `git commit -m "Description"`
5. Push: `git push -u origin feature/my-feature`
6. Create pull request

**Do not commit:**
- `.env` files
- `*.db` files
- `__pycache__/` directories
- `node_modules/`
- Virtual environments

## Project Conventions

**Python:**
- Use type hints for all function signatures
- Docstrings for public classes and functions
- Dataclasses for configuration and results
- Pydantic for API schemas
- Pytest for testing

**TypeScript:**
- Strict mode enabled
- Interfaces for data shapes
- Props types for components
- Axios for HTTP client
- Avoid `any` type

**Testing:**
- Unit tests for mathematical functions
- Validation tests for numerical accuracy
- Integration tests for API endpoints
- Test file naming: `test_<module>.py`

## Troubleshooting

**Backend won't start:**
- Verify Python version: `python --version` (should be 3.11+)
- Verify virtual environment activated (see `(.venv)` in prompt)
- Reinstall dependencies: `pip install -r requirements.txt`

**Frontend won't start:**
- Verify Node version: `node --version` (should be 20+)
- Delete `node_modules/` and reinstall: `npm install`
- Clear Vite cache: `npx vite --force`

**Tests failing:**
- Run with verbose output: `pytest -v`
- Run single test: `pytest tests/unit/test_specific.py::test_name -v`
- Check imports and virtual environment

## Resources

- FastAPI Docs: https://fastapi.tiangolo.com/
- React Docs: https://react.dev/
- SciPy solve_ivp: https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html
- Plotly.js: https://plotly.com/javascript/
