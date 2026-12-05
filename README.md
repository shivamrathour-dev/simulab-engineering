# SimuLab — Engineering Simulation & Analysis Studio

Open-source engineering simulation platform for dynamic system analysis, control design, and interactive visualization.

## Features (MVP)

- **DC Motor Open-Loop Simulation** — Mathematically validated armature-controlled DC motor model
- **Interactive Parameter Configuration** — Real-time parameter input with validation
- **Real-Time Plotly Visualization** — Interactive time-domain charts with zoom, pan, and hover
- **Reproducible Results** — Full solver metadata and parameter tracking

## Tech Stack

- **Frontend:** React + TypeScript + Vite + Plotly.js
- **Backend:** Python + FastAPI + Pydantic
- **Numerical:** NumPy + SciPy (solve_ivp)
- **Database:** SQLite (future Phase 3)

## Project Structure

```
simulab-engineering/
├── simulation_engine/    # Independent numerical engine (pure Python)
├── backend/              # FastAPI web service
├── frontend/             # React TypeScript UI
├── tests/                # Pytest suite
├── docs/                 # Documentation
└── .kiro/                # Agent skills (Kiro IDE)
```

## Setup

### Prerequisites

- Python 3.11 or 3.12
- Node.js 20 LTS or later
- PowerShell 7+ (Windows)
- Git

### Backend Setup

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

**Start backend server (from repository root):**
```powershell
python -m uvicorn app.main:app --app-dir backend --reload
```

Backend runs at: http://127.0.0.1:8000

API docs at: http://127.0.0.1:8000/docs

### Frontend Setup

```powershell
cd frontend
npm install
npm run dev
```

Frontend runs at: http://localhost:5173

## Development

### Three-Terminal Workflow

**Terminal 1 (Backend):**
```powershell
python -m uvicorn app.main:app --app-dir backend --reload
```

**Terminal 2 (Frontend):**
```powershell
cd frontend
npm run dev
```

**Terminal 3 (Testing):**
```powershell
cd backend
.\.venv\Scripts\Activate.ps1
pytest -v
```

### Code Quality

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

# Build
npm run build
```

## Testing

```powershell
cd backend
pytest -v                # Run all tests
pytest tests/unit/ -v    # Unit tests only
pytest tests/validation/ -v  # Numerical validation tests
pytest --cov=simulation_engine --cov=app  # With coverage
```

## Documentation

- [Architecture](docs/architecture.md) — Complete technical specification
- [Architecture Summary](docs/architecture-summary.md) — Visual overview
- [Phase 0 Tasks](docs/phase0-tasks.md) — Foundation implementation checklist
- [Development Guide](docs/development.md) — Setup and contribution guide
- [DC Motor Model](docs/models/dc_motor.md) — Mathematical model specification

## Roadmap

- **Phase 0: Foundation** ✅ — Project structure, dependencies, dev environment
- **Phase 1: MVP** ✅ — DC motor open-loop simulation with professional UI
- **Phase 2: Control** ⏳ — PID closed-loop control
- **Phase 3: Persistence** ⏳ — Experiment save/load/compare
- **Phase 4: Models** ⏳ — Mass-spring-damper, linear systems
- **Phase 5: Analysis** ⏳ — Frequency-domain analysis (Bode, Nyquist)

## Current Status: Phase 1 Complete

✅ Project structure created  
✅ Simulation engine implemented  
✅ Backend API functional  
✅ Professional UI with dark theme  
✅ DC motor open-loop simulation working  
✅ Plotly visualization integrated  
✅ 70/70 tests passing  
✅ Mathematically validated (1% tolerance)

**Next:** Phase 2 — Implement PID closed-loop control

## License

MIT License — See LICENSE file for details

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines and conventions.

## Contact

For questions or contributions, open an issue on GitHub.
