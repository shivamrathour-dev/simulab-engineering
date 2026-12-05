# Phase 0: Foundation — Implementation Tasks

## Overview

Phase 0 establishes the complete project structure, dependencies, and development environment for SimuLab. No simulation logic is implemented yet.

**Goal:** Working dev environment with backend and frontend servers running.

---

## Task Checklist

### 1. Create Simulation Engine Package Structure

**Files to create:**
```
simulation_engine/
├── __init__.py
├── types.py
├── models/
│   ├── __init__.py
│   └── base.py
├── solvers/
│   ├── __init__.py
│   └── ode_solver.py
└── validation/
    ├── __init__.py
    └── validators.py
```

**Initial content:**
- `__init__.py`: Package version and exports (empty for now)
- `types.py`: Shared type definitions (dataclasses for parameters, results)
- `models/base.py`: Abstract base class for dynamic system models
- `solvers/ode_solver.py`: Placeholder for solve_ivp wrapper
- `validation/validators.py`: Parameter validation utilities

---

### 2. Create Backend Package Structure

**Files to create:**
```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── simulation.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── simulation_service.py
│   └── schemas/
│       ├── __init__.py
│       └── simulation.py
├── requirements.txt
├── requirements-dev.txt
└── pyproject.toml
```

**Initial content:**
- `main.py`: FastAPI app with health check endpoint
- `config.py`: Configuration with computational limits
- `api/simulation.py`: Empty router (endpoint added in Phase 1)
- `services/simulation_service.py`: Placeholder service
- `schemas/simulation.py`: Placeholder Pydantic models

---

### 3. Create Test Structure

**Files to create:**
```
tests/
├── __init__.py
├── conftest.py
├── unit/
│   ├── __init__.py
│   └── test_placeholder.py
├── validation/
│   └── __init__.py
└── integration/
    └── __init__.py
```

**Initial content:**
- `conftest.py`: Shared pytest fixtures
- `test_placeholder.py`: Simple passing test to verify pytest works

---

### 4. Create Frontend Project

**Command:**
```powershell
cd frontend
npm create vite@latest . -- --template react-ts
```

**Files to create:**
```
frontend/
├── src/
│   ├── api/
│   │   └── simulation.ts
│   ├── components/
│   │   ├── common/
│   │   ├── charts/
│   │   └── forms/
│   ├── pages/
│   │   └── SimulationPage.tsx
│   ├── types/
│   │   └── simulation.ts
│   ├── utils/
│   ├── App.tsx
│   ├── main.tsx
│   └── App.css
├── public/
├── index.html
├── package.json
├── tsconfig.json
├── vite.config.ts
└── .eslintrc.cjs
```

**Initial content:**
- `App.tsx`: Simple placeholder UI with header
- `SimulationPage.tsx`: Empty page component
- `api/simulation.ts`: Placeholder API client
- `types/simulation.ts`: TypeScript interfaces matching backend schemas

---

### 5. Create Dependencies Files

#### backend/requirements.txt
```txt
fastapi==0.115.0
uvicorn[standard]==0.32.0
pydantic==2.9.0
pydantic-settings==2.6.0
python-multipart==0.0.9
numpy==2.1.0
scipy==1.14.0
```

#### backend/requirements-dev.txt
```txt
pytest==8.3.0
pytest-asyncio==0.24.0
httpx==0.27.0
ruff==0.7.0
mypy==1.11.0
```

#### backend/pyproject.toml
```toml
[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[project]
name = "simulab-backend"
version = "0.1.0"
description = "SimuLab backend API"
requires-python = ">=3.11"

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = "-v --strict-markers"

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.ruff.lint]
select = ["E", "F", "W", "I", "N", "UP", "B", "A", "C4", "ISC", "PIE", "T20", "RET", "SIM", "ARG"]
ignore = []

[tool.mypy]
python_version = "3.11"
strict = true
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
```

#### frontend/package.json (additional dependencies)
```json
{
  "dependencies": {
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "plotly.js": "^2.35.0",
    "react-plotly.js": "^2.6.0",
    "axios": "^1.7.0"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.3.0",
    "@types/react": "^18.3.0",
    "@types/react-dom": "^18.3.0",
    "@types/plotly.js": "^2.33.0",
    "typescript": "^5.6.0",
    "vite": "^6.0.0",
    "eslint": "^9.0.0",
    "@typescript-eslint/eslint-plugin": "^8.0.0",
    "@typescript-eslint/parser": "^8.0.0"
  }
}
```

---

### 6. Create Configuration Files

#### .gitignore (project root)
```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
.venv/
venv/
ENV/
env/
.pytest_cache/
.coverage
htmlcov/
*.egg-info/
dist/
build/

# Node
node_modules/
dist/
.vite/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Project specific
*.db
*.sqlite
*.sqlite3
.env
.env.local

# Logs
*.log
npm-debug.log*
yarn-debug.log*
yarn-error.log*
```

#### README.md (project root)
```markdown
# SimuLab — Engineering Simulation & Analysis Studio

Open-source engineering simulation platform for dynamic system analysis, control design, and interactive visualization.

## Features (MVP)

- DC motor open-loop simulation
- Interactive parameter configuration
- Real-time Plotly visualization
- Mathematically validated results

## Tech Stack

- **Frontend:** React + TypeScript + Vite + Plotly.js
- **Backend:** Python + FastAPI + Pydantic
- **Numerical:** NumPy + SciPy (solve_ivp)
- **Database:** SQLite (future)

## Setup

### Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

Backend runs at: http://127.0.0.1:8000

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

Frontend runs at: http://localhost:5173

## Testing

```powershell
cd backend
pytest -v
pytest --cov=simulation_engine --cov=app
```

## Documentation

- [Architecture](docs/architecture.md)
- [DC Motor Model](docs/models/dc_motor.md)
- [Development Guide](docs/development.md)

## Project Structure

```
simulab-engineering/
├── simulation_engine/    # Independent numerical engine
├── backend/              # FastAPI web service
├── frontend/             # React TypeScript UI
├── tests/                # Pytest suite
├── docs/                 # Documentation
└── .kiro/                # Agent skills
```

## License

MIT (or specify your license)
```

---

### 7. Create Documentation Files

#### docs/development.md
```markdown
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
```

#### docs/models/dc_motor.md
```markdown
# DC Motor Mathematical Model

## Overview

Armature-controlled permanent-magnet DC motor with coupled electrical and mechanical dynamics.

## Governing Equations

**Electrical:**
```
V(t) = L·di/dt + R·i(t) + Ke·ω(t)
```

**Mechanical:**
```
J·dω/dt + b·ω(t) = Kt·i(t) - τ_load(t)
```

## State-Space Form

**State vector:** `x = [i, ω]ᵀ`

**Dynamics:**
```
di/dt = -(R/L)·i - (Ke/L)·ω + (1/L)·V
dω/dt = (Kt/J)·i - (b/J)·ω - (1/J)·τ_load
```

**State matrix:**
```
A = [ -R/L    -Ke/L  ]
    [  Kt/J    -b/J  ]
```

## Parameters

| Symbol | Description | Units | Typical Range |
|--------|-------------|-------|---------------|
| R | Armature resistance | Ω | 0.1 - 10 |
| L | Armature inductance | H | 0.001 - 1.0 |
| J | Rotor inertia | kg⋅m² | 0.0001 - 0.1 |
| b | Viscous friction | N⋅m⋅s/rad | 0.001 - 1.0 |
| Kt | Torque constant | N⋅m/A | 0.001 - 0.1 |
| Ke | Back-EMF constant | V⋅s/rad | 0.001 - 0.1 |

**Convention:** Kt = Ke in SI units.

## Eigenvalue Analysis

**Characteristic equation:**
```
λ² + (R/L + b/J)·λ + (R·b + Ke·Kt)/(L·J) = 0
```

**Eigenvalues:**
```
λ₁, λ₂ = -[(R/L + b/J) ± √Δ] / 2
where Δ = (R/L + b/J)² - 4(R·b + Ke·Kt)/(L·J)
```

**Stability:** Both eigenvalues have negative real parts for positive parameters.

**Response type:**
- Δ > 0: Overdamped (two real poles)
- Δ = 0: Critically damped
- Δ < 0: Underdamped (complex conjugate poles)

## Steady-State Analysis

**Zero load, constant voltage:**
```
ω_ss = (Kt·V) / (Kt·Ke + R·b)
i_ss = (b·V) / (Kt·Ke + R·b)
```

**Non-zero load:**
```
ω_ss = (Kt·V - R·τ_load) / (Kt·Ke + R·b)
i_ss = (b·V + Ke·τ_load) / (Kt·Ke + R·b)
```

## Time Constants

**Electrical (approximate):** `τ_e ≈ L/R`
**Mechanical (approximate):** `τ_m ≈ J/b`

These are uncoupled approximations valid when time scales are well-separated.

## Sign Conventions

- Positive V: drives current into motor
- Positive i: produces positive torque
- Positive ω: counterclockwise rotation
- Positive τ_load: opposes motor torque
- Ke·ω: opposes applied voltage (back-EMF)

## Validation Tests

1. Zero input decay test
2. Zero load steady-state test
3. Non-zero load steady-state test
4. Eigenvalue stability verification
5. Solver convergence test

## References

- Ogata, K. (2010). Modern Control Engineering (5th ed.)
- Nise, N. S. (2015). Control Systems Engineering (7th ed.)
```

---

### 8. Installation and Verification Commands

**Commands to execute (PowerShell):**

```powershell
# 1. Create backend virtual environment
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Verify backend dependencies
python -c "import fastapi, uvicorn, pydantic, numpy, scipy; print('Backend dependencies OK')"

# 2. Install frontend dependencies
cd ..\frontend
npm install

# Verify frontend dependencies
npm list react react-dom typescript vite axios plotly.js

# 3. Run backend health check
cd ..\backend
.\.venv\Scripts\Activate.ps1
# Start server in background (or separate terminal)
uvicorn app.main:app --host 127.0.0.1 --port 8000 &

# Test health endpoint
curl http://127.0.0.1:8000/health

# Expected output: {"status":"healthy","version":"0.1.0"}

# 4. Run frontend dev server
cd ..\frontend
npm run dev

# Expected output: Local: http://localhost:5173/

# 5. Run tests
cd ..\backend
pytest -v

# Expected output: 1 passed (placeholder test)
```

---

## Expected File Tree After Phase 0

```
simulab-engineering/
│
├── simulation_engine/
│   ├── __init__.py
│   ├── types.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── base.py
│   ├── solvers/
│   │   ├── __init__.py
│   │   └── ode_solver.py
│   └── validation/
│       ├── __init__.py
│       └── validators.py
│
├── backend/
│   ├── .venv/                   (created, not committed)
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   └── simulation.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   └── simulation_service.py
│   │   └── schemas/
│   │       ├── __init__.py
│   │       └── simulation.py
│   ├── requirements.txt
│   ├── requirements-dev.txt
│   └── pyproject.toml
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── unit/
│   │   ├── __init__.py
│   │   └── test_placeholder.py
│   ├── validation/
│   │   └── __init__.py
│   └── integration/
│       └── __init__.py
│
├── frontend/
│   ├── node_modules/            (created, not committed)
│   ├── src/
│   │   ├── api/
│   │   │   └── simulation.ts
│   │   ├── components/
│   │   │   ├── common/
│   │   │   ├── charts/
│   │   │   └── forms/
│   │   ├── pages/
│   │   │   └── SimulationPage.tsx
│   │   ├── types/
│   │   │   └── simulation.ts
│   │   ├── utils/
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   └── App.css
│   ├── public/
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   ├── tsconfig.json
│   ├── vite.config.ts
│   └── .eslintrc.cjs
│
├── docs/
│   ├── architecture.md          (created)
│   ├── phase0-tasks.md          (this file)
│   ├── development.md           (created)
│   └── models/
│       └── dc_motor.md          (created)
│
├── .kiro/                       (existing, not modified)
│   └── skills/
├── .agents/                     (existing, not modified)
│   └── skills/
├── .git/                        (existing)
├── .gitignore                   (created)
├── README.md                    (created)
└── README.txt                   (existing)
```

---

## Success Criteria for Phase 0

**All criteria must be met before proceeding to Phase 1:**

1. ✅ Folder structure matches specification
2. ✅ Backend virtual environment created and activated
3. ✅ All backend dependencies installed without errors
4. ✅ All frontend dependencies installed without errors
5. ✅ Backend dev server starts: `uvicorn app.main:app --reload`
6. ✅ Health endpoint responds: `GET /health` returns 200
7. ✅ Frontend dev server starts: `npm run dev`
8. ✅ Frontend loads in browser at http://localhost:5173
9. ✅ Placeholder test passes: `pytest -v`
10. ✅ No linting errors: `ruff check .`
11. ✅ No type errors: `mypy simulation_engine/ app/`
12. ✅ Git status clean (no untracked sensitive files)

---

## Phase 0 Deliverables Summary

**Created Files:** ~40 files
**Installed Packages:** ~50 Python packages, ~200 npm packages
**Working Servers:** Backend (port 8000), Frontend (port 5173)
**Tests Passing:** 1 placeholder test

**Time Estimate:** 1-2 hours (mostly installation time)

**After Phase 0 completion, the project will be ready for Phase 1 (DC motor simulation implementation).**
