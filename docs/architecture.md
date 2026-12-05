# SimuLab — Technical Architecture (Revised)

## Project Vision

SimuLab is an open-source engineering simulation and analysis studio focused on:
- **Mathematically correct** dynamic system simulation
- **Interactive visualization** of time-domain responses
- **Reproducible experiments** with full parameter and solver metadata
- **Professional scientific interface** suitable for engineering education and practical analysis

**Not:** A MATLAB/Simulink replacement. We prioritize small, correct, documented vertical slices over breadth.

---

## Architecture Overview

### Four-Layer Architecture

```
┌─────────────────────────────────────────────────────┐
│  Frontend (React + TypeScript + Vite)                │
│  - Interactive parameter forms                       │
│  - Plotly.js visualizations                          │
│  - Experiment management UI                          │
└──────────────────┬──────────────────────────────────┘
                   │ REST API (JSON)
┌──────────────────▼──────────────────────────────────┐
│  Backend (Python + FastAPI)                          │
│  - Thin route handlers (validation only)             │
│  - Request/response schemas (Pydantic)               │
│  - Service layer (orchestration)                     │
│  - Persistence repository (SQLite)                   │
└──────────────────┬──────────────────────────────────┘
                   │ Function calls (pure Python)
┌──────────────────▼──────────────────────────────────┐
│  Simulation Engine (Independent Package)             │
│  - Mathematical models (state-space equations)       │
│  - ODE solvers (solve_ivp wrappers)                  │
│  - Control systems (future: PID, transfer functions) │
│  - Response metrics and analysis (future)            │
│  - NO FastAPI imports or dependencies                │
└──────────────────┬──────────────────────────────────┘
                   │ Uses
┌──────────────────▼──────────────────────────────────┐
│  Numerical Libraries (NumPy + SciPy)                 │
└─────────────────────────────────────────────────────┘
```

### Key Design Principles

1. **Independence**: Simulation engine is a standalone Python package with no web framework dependencies
2. **Explicit contracts**: Type-annotated interfaces with units, bounds, and validation
3. **No fake data**: Every plot shows actual solver output or an error state
4. **Reproducibility**: Save complete metadata (model version, parameters, solver settings, tolerances)
5. **Fail visibly**: Invalid inputs, solver failures, and numerical issues surface with actionable messages
6. **Bounded computation**: Explicit limits on duration, sample count, and workload prevent resource exhaustion

---

## Folder Structure (Revised)

```
simulab-engineering/
│
├── simulation_engine/           # Independent simulation package (pure Python)
│   ├── __init__.py
│   ├── models/                 # Dynamic system models
│   │   ├── __init__.py
│   │   ├── base.py            # Abstract model interface
│   │   └── dc_motor.py        # DC motor state-space model
│   ├── solvers/                # ODE integration wrappers
│   │   ├── __init__.py
│   │   └── ode_solver.py      # solve_ivp wrapper with validation
│   ├── validation/             # Parameter and result validation
│   │   ├── __init__.py
│   │   └── validators.py
│   └── types.py                # Shared type definitions (dataclasses)
│
├── backend/                     # Python + FastAPI web service
│   ├── app/
│   │   ├── api/                # Route handlers (thin, validation only)
│   │   │   ├── __init__.py
│   │   │   ├── simulation.py
│   │   │   └── experiments.py  # (future: Phase 3)
│   │   ├── services/           # Business logic orchestration
│   │   │   ├── __init__.py
│   │   │   └── simulation_service.py
│   │   ├── repository/         # Persistence layer (future: Phase 3)
│   │   │   ├── __init__.py
│   │   │   └── experiment_repository.py
│   │   ├── schemas/            # Pydantic request/response models
│   │   │   ├── __init__.py
│   │   │   └── simulation.py
│   │   ├── database.py         # SQLite connection (future: Phase 3)
│   │   ├── config.py           # Application config and limits
│   │   └── main.py             # FastAPI app entry
│   ├── requirements.txt
│   ├── requirements-dev.txt
│   └── pyproject.toml          # pytest, ruff, mypy config
│
├── tests/                       # All tests (pytest)
│   ├── unit/                   # Model equations, solvers
│   │   ├── test_dc_motor_model.py
│   │   ├── test_dc_motor_derivatives.py
│   │   ├── test_dc_motor_eigenvalues.py
│   │   └── test_ode_solver.py
│   ├── validation/             # Numerical accuracy tests
│   │   ├── test_dc_motor_steady_state.py
│   │   ├── test_dc_motor_zero_input.py
│   │   ├── test_dc_motor_zero_load.py
│   │   └── test_solver_convergence.py
│   ├── integration/            # API endpoint tests
│   │   └── test_simulation_api.py
│   └── conftest.py             # Shared fixtures
│
├── frontend/                    # React + TypeScript + Vite
│   ├── src/
│   │   ├── api/               # API client services
│   │   │   └── simulation.ts
│   │   ├── components/        # Reusable UI components
│   │   │   ├── common/       # Buttons, inputs, cards
│   │   │   ├── charts/       # Plotly wrappers
│   │   │   │   └── TimeDomainChart.tsx
│   │   │   └── forms/        # Parameter forms
│   │   │       └── DCMotorForm.tsx
│   │   ├── pages/            # Page-level orchestration
│   │   │   └── SimulationPage.tsx
│   │   ├── types/            # TypeScript interfaces
│   │   │   └── simulation.ts
│   │   ├── utils/            # Formatting, validation
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   └── App.css
│   ├── public/
│   ├── index.html
│   ├── package.json
│   ├── tsconfig.json
│   ├── vite.config.ts
│   └── .eslintrc.cjs
│
├── docs/                        # Documentation
│   ├── architecture.md         # This document
│   ├── development.md          # Setup and contribution guide
│   └── models/                 # Mathematical model specifications
│       └── dc_motor.md
│
├── .kiro/                      # Agent skills (existing, do not modify)
│   └── skills/
├── .agents/                     # Agent skills (existing, do not modify)
│   └── skills/
├── .gitignore
├── README.md
└── README.txt                   # Skills pack instructions (existing)
```

---

## Dependency Specification

### Simulation Engine Dependencies
```txt
# No external dependencies beyond NumPy/SciPy
# Specified in backend/requirements.txt
```

### Backend Dependencies

**Core:**
```txt
fastapi==0.115.0
uvicorn[standard]==0.32.0
pydantic==2.9.0
pydantic-settings==2.6.0
python-multipart==0.0.9
```

**Numerical Computing:**
```txt
numpy==2.1.0
scipy==1.14.0
```

**Database (Phase 3):**
```txt
aiosqlite==0.20.0
```

**Dev/Test:**
```txt
pytest==8.3.0
pytest-asyncio==0.24.0
httpx==0.27.0
ruff==0.7.0
mypy==1.11.0
```

### Frontend Dependencies

**Core:**
```json
{
  "react": "^18.3.1",
  "react-dom": "^18.3.1",
  "typescript": "^5.6.0",
  "vite": "^6.0.0"
}
```

**UI & Visualization:**
```json
{
  "plotly.js": "^2.35.0",
  "react-plotly.js": "^2.6.0"
}
```

**HTTP Client:**
```json
{
  "axios": "^1.7.0"
}
```

**Dev Dependencies:**
```json
{
  "@vitejs/plugin-react": "^4.3.0",
  "@types/react": "^18.3.0",
  "@types/react-dom": "^18.3.0",
  "@types/plotly.js": "^2.33.0",
  "eslint": "^9.0.0",
  "@typescript-eslint/eslint-plugin": "^8.0.0",
  "@typescript-eslint/parser": "^8.0.0",
  "vite": "^6.0.0"
}
```

---

## Mathematical Model Design: DC Motor

### Governing Equations

**Electrical Subsystem:**
```
V(t) = L·di/dt + R·i(t) + Ke·ω(t)
```

**Mechanical Subsystem:**
```
J·dω/dt + b·ω(t) = Kt·i(t) - τ_load(t)
```

### State-Space Representation

**State Vector:**
```
x = [i, ω]ᵀ
where:
  i  = armature current (A)
  ω  = angular speed (rad/s)
```

**State Equations:**
```
dx/dt = A·x + B·u

di/dt = -(R/L)·i - (Ke/L)·ω + (1/L)·V
dω/dt = (Kt/J)·i - (b/J)·ω - (1/J)·τ_load
```

**State Matrix:**
```
A = [ -R/L    -Ke/L  ]
    [  Kt/J    -b/J  ]
```

**Input Matrix:**
```
B = [ 1/L    0    ]     u = [ V        ]
    [ 0     -1/J  ]         [ τ_load   ]
```

### Parameters and Units

| Parameter | Symbol | Units | Physical Meaning |
|-----------|--------|-------|------------------|
| Armature resistance | R | Ω | Electrical resistance |
| Armature inductance | L | H | Electrical inductance |
| Rotor inertia | J | kg⋅m² | Mechanical inertia |
| Viscous friction | b | N⋅m⋅s/rad | Damping coefficient |
| Torque constant | Kt | N⋅m/A | Current to torque |
| Back-EMF constant | Ke | V⋅s/rad | Speed to voltage |

**SI Unit Convention:** Kt and Ke are numerically equal when using SI units consistently.

### Time-Scale Analysis

**Electrical Time Constant (Approximate):**
```
τ_e ≈ L/R
```
Governs current response when mechanical dynamics are slow.

**Mechanical Time Constant (Approximate):**
```
τ_m ≈ J/b
```
Governs speed response when electrical dynamics are fast.

**Important:** These are **uncoupled approximations** valid when subsystems have widely separated time scales. The true coupled dynamics are determined by the eigenvalues of the state matrix A.

### Eigenvalue Analysis

The coupled motor dynamics are governed by the eigenvalues of:
```
A = [ -R/L    -Ke/L  ]
    [  Kt/J    -b/J  ]
```

**Characteristic Equation:**
```
det(λI - A) = 0
λ² + (R/L + b/J)·λ + (R·b + Ke·Kt)/(L·J) = 0
```

**Eigenvalues:**
```
λ₁, λ₂ = -[(R/L + b/J) ± √Δ] / 2

where Δ = (R/L + b/J)² - 4(R·b + Ke·Kt)/(L·J)
```

**Stability:** System is asymptotically stable if both eigenvalues have negative real parts.
- For positive R, L, J, b, Kt, Ke: both eigenvalues are in the left half-plane.

**Discriminant Cases:**
- Δ > 0: Two distinct real eigenvalues (overdamped)
- Δ = 0: Repeated real eigenvalue (critically damped)
- Δ < 0: Complex conjugate pair (underdamped, oscillatory)

### Steady-State Analysis

**Zero Load, Constant Voltage:**
```
At steady state: di/dt = 0, dω/dt = 0

From electrical equation:  i_ss = (V - Ke·ω_ss) / R
From mechanical equation:  ω_ss = Kt·i_ss / b

Solving:
ω_ss = (Kt·V) / (Kt·Ke + R·b)
i_ss = (b·V) / (Kt·Ke + R·b)
```

**Non-Zero Load:**
```
ω_ss = (Kt·V - R·τ_load) / (Kt·Ke + R·b)
i_ss = (b·V + Ke·τ_load) / (Kt·Ke + R·b)
```

### Sign Conventions

- **Positive voltage V:** Drives current into motor
- **Positive current i:** Produces positive torque
- **Positive angular speed ω:** Counterclockwise rotation (right-hand rule)
- **Positive load torque τ_load:** Opposes motor torque (resistive load)
- **Back-EMF Ke·ω:** Opposes applied voltage (Lenz's law)

### Validation Strategy

**Unit Tests:**
1. State derivative calculation with known parameters
2. Parameter validation (reject negative R, L, J, b, Kt, Ke)
3. Zero-denominator detection (L=0, J=0)
4. Eigenvalue calculation and stability check

**Numerical Validation Tests:**
1. **Zero input, zero load:** System should decay to rest from non-zero initial conditions
2. **Zero load, constant voltage:** Compare steady-state speed to analytical ω_ss
3. **Non-zero load, constant voltage:** Verify steady-state matches analytical solution
4. **Solver convergence:** Tighten rtol/atol and verify solution stability
5. **Time-constant approximation:** Verify τ_e and τ_m are reasonable for well-separated dynamics

**Post-Simulation Checks:**
1. Solver success status
2. All output arrays finite (no NaN, inf)
3. Time array monotonic increasing
4. Array lengths consistent

---

## PID Controller Design (Future: Phase 2)

**Important:** PID implementation is **not part of MVP**. This section documents the required numerical approach for future implementation.

### Numerical Implementation Strategy

**Problem:** A PID controller has internal states (integral accumulator, filtered derivative state) that must evolve consistently with the plant dynamics. Naive implementation within `solve_ivp` RHS calls can lead to incorrect state updates due to:
- Multiple RHS evaluations per time step (Runge-Kutta stages)
- Rejected steps during adaptive integration
- Inconsistent integral/derivative state evolution

### Two Valid Approaches

#### Approach A: Augmented Continuous-Time State Vector

**State Augmentation:**
```
Plant states:      x_plant = [i, ω]ᵀ
Controller states: x_ctrl = [∫e dt, D_filtered]ᵀ
Augmented state:   x_aug = [x_plant, x_ctrl]ᵀ
```

**Augmented Dynamics:**
```
di/dt = -(R/L)·i - (Ke/L)·ω + (1/L)·u_pid
dω/dt = (Kt/J)·i - (b/J)·ω - (1/J)·τ_load

d(∫e)/dt = e = r(t) - ω
dD/dt = (1/τ_f)·(de/dt - D)

where:
  e = error signal
  r(t) = reference setpoint
  D = filtered derivative state
  τ_f = derivative filter time constant
```

**PID Output:**
```
u_pid = Kp·e + Ki·∫e + Kd·D
```

**Anti-Windup:** Clamp integral state when output saturates.

#### Approach B: Fixed-Step Discrete PID Controller

**Discretization:**
Use a fixed communication interval Δt between continuous-time plant (solved with `solve_ivp`) and discrete PID controller.

**Algorithm:**
```
For each control step k:
  1. Measure plant output: y[k] = ω(t_k)
  2. Compute error: e[k] = r[k] - y[k]
  3. Update integral: I[k] = I[k-1] + Ki·e[k]·Δt (with anti-windup)
  4. Update filtered derivative: D[k] = α·D[k-1] + (1-α)·(e[k] - e[k-1])/Δt
  5. Compute control: u[k] = Kp·e[k] + I[k] + Kd·D[k]
  6. Apply saturation: u_sat[k] = clamp(u[k], u_min, u_max)
  7. Simulate plant from t_k to t_{k+1} with constant input u_sat[k]
```

**Derivative Filter:**
```
α = τ_f / (τ_f + Δt)
where τ_f is the derivative filter time constant
```

**Anti-Windup:**
```
If u[k] ≠ u_sat[k]:
  I[k] = I[k] - Kb·(u[k] - u_sat[k])·Δt
where Kb is the back-calculation gain (typically 1/Ki)
```

### Implementation Recommendation for Phase 2

**Use Approach A (augmented state)** for SimuLab because:
- Single unified ODE system
- Consistent time-step handling by `solve_ivp`
- No synchronization issues between plant and controller
- Derivative filtering is naturally continuous-time

**Requirements:**
1. Augmented RHS function with controller state derivatives
2. Augmented initial condition vector
3. Saturation and anti-windup logic in RHS
4. Explicit derivative filter time constant (e.g., τ_f = 0.01/Kd)
5. Test cases for P-only, PI, PD, and full PID with saturation

---

## API Design (MVP: Open-Loop Only)

### Single Endpoint for MVP

#### Simulate Open-Loop DC Motor

```
POST /api/v1/simulation/dc-motor/open-loop
```

**Request Schema:**
```json
{
  "parameters": {
    "R": 1.0,           // Ohms
    "L": 0.5,           // Henry
    "J": 0.01,          // kg⋅m²
    "b": 0.1,           // N⋅m⋅s/rad
    "Kt": 0.01,         // N⋅m/A
    "Ke": 0.01          // V⋅s/rad
  },
  "initial_conditions": {
    "current_A": 0.0,
    "angular_speed_rad_s": 0.0
  },
  "input_voltage": {
    "type": "step",
    "amplitude": 12.0,  // Volts
    "start_time": 0.0
  },
  "load_torque": {
    "type": "constant",
    "value": 0.0        // N⋅m
  },
  "simulation_config": {
    "duration_s": 1.0,
    "max_samples": 10000,
    "solver": "RK45",
    "rtol": 1e-6,
    "atol": 1e-9,
    "max_step": null
  }
}
```

**Validation Rules:**
- All parameters > 0
- duration_s: 0.001 ≤ duration ≤ 60.0
- max_samples: 100 ≤ samples ≤ 100000
- solver: one of ["RK45", "RK23", "DOP853", "BDF"]
- rtol: 1e-12 ≤ rtol ≤ 1e-3
- atol: 1e-15 ≤ atol ≤ 1e-6

**Response Schema (Success):**
```json
{
  "success": true,
  "time": [0.0, 0.001, 0.002, ...],
  "states": {
    "current_A": [0.0, 0.05, 0.08, ...],
    "angular_speed_rad_s": [0.0, 0.01, 0.03, ...]
  },
  "outputs": {
    "torque_Nm": [0.0, 0.0005, 0.0008, ...],
    "back_emf_V": [0.0, 0.0001, 0.0003, ...]
  },
  "solver_info": {
    "solver": "RK45",
    "nfev": 234,
    "njev": 0,
    "nlu": 0,
    "status": 0,
    "message": "The solver successfully reached the end of the integration interval.",
    "success": true
  },
  "metadata": {
    "model_type": "dc_motor",
    "model_version": "1.0.0",
    "simulation_config": { /* echo input config */ },
    "timestamp": "2025-01-27T10:30:00Z"
  }
}
```

**Response Schema (Failure):**
```json
{
  "success": false,
  "error": {
    "type": "SOLVER_FAILURE" | "INVALID_PARAMETERS" | "NON_FINITE_VALUES" | "COMPUTATION_LIMIT_EXCEEDED",
    "message": "Human-readable error description",
    "details": { /* additional diagnostic info */ }
  }
}
```

**Error Types:**
- `INVALID_PARAMETERS`: Parameter validation failed (negative values, out of range)
- `SOLVER_FAILURE`: `solve_ivp` did not converge or returned error status
- `NON_FINITE_VALUES`: NaN or inf detected in results
- `COMPUTATION_LIMIT_EXCEEDED`: Simulation duration or sample count too large

### Computational Limits

**Hard Limits (enforced in backend config):**
```python
MAX_DURATION_S = 60.0           # Maximum simulation time
MAX_SAMPLES = 100_000           # Maximum output samples
MAX_SOLVER_STEPS = 1_000_000    # Maximum solver RHS evaluations
REQUEST_TIMEOUT_S = 30.0        # HTTP request timeout
```

**Rationale:**
- Prevent resource exhaustion
- Ensure API responsiveness
- Avoid accidental long-running simulations

---

## Testing Strategy (MVP Focus)

### 1. Unit Tests (simulation_engine)

**File:** `tests/unit/test_dc_motor_model.py`

**Coverage:**
- Parameter validation (positive values, type checking)
- Zero-denominator detection (L=0, J=0)
- State vector shape and type
- Output calculation (torque, back-EMF)

**File:** `tests/unit/test_dc_motor_derivatives.py`

**Coverage:**
- State derivative calculation with known parameters
- Verification against hand-calculated values
- Edge cases: zero voltage, zero load

**File:** `tests/unit/test_dc_motor_eigenvalues.py`

**Coverage:**
- Eigenvalue calculation for typical parameters
- Stability verification (negative real parts)
- Overdamped, critically damped, underdamped cases

**File:** `tests/unit/test_ode_solver.py`

**Coverage:**
- Solver wrapper parameter validation
- Solver success/failure detection
- Non-finite value detection
- Time array monotonicity

### 2. Numerical Validation Tests (simulation_engine)

**File:** `tests/validation/test_dc_motor_zero_input.py`

**Test Case:** Zero voltage, zero load, non-zero initial conditions
```python
# Parameters: R=1.0, L=0.5, J=0.01, b=0.1, Kt=Ke=0.01
# Initial: i(0)=1.0 A, ω(0)=10.0 rad/s
# Input: V=0, τ_load=0
# Expected: Both states decay to zero
# Validation: |i(t_final)| < 0.001, |ω(t_final)| < 0.001
```

**File:** `tests/validation/test_dc_motor_zero_load.py`

**Test Case:** Constant voltage, zero load
```python
# Parameters: R=1.0, L=0.5, J=0.01, b=0.1, Kt=Ke=0.01
# Input: V=12.0, τ_load=0
# Expected: ω_ss = (Kt·V) / (Kt·Ke + R·b)
# Validation: |ω(t_final) - ω_ss| / ω_ss < 0.01 (1% error)
```

**File:** `tests/validation/test_dc_motor_nonzero_load.py`

**Test Case:** Constant voltage, constant load
```python
# Parameters: R=1.0, L=0.5, J=0.01, b=0.1, Kt=Ke=0.01
# Input: V=12.0, τ_load=0.005
# Expected: ω_ss = (Kt·V - R·τ_load) / (Kt·Ke + R·b)
# Validation: |ω(t_final) - ω_ss| / ω_ss < 0.01
```

**File:** `tests/validation/test_solver_convergence.py`

**Test Case:** Convergence with tightening tolerances
```python
# Run same simulation with rtol = [1e-6, 1e-8, 1e-10]
# Verify that final state values converge
# Example: |ω_1e-8 - ω_1e-10| / ω_1e-10 < 0.001
```

### 3. API Integration Tests (backend)

**File:** `tests/integration/test_simulation_api.py`

**Coverage:**
- Valid request returns 200 with correct schema
- Invalid parameters return 422 with validation errors
- Negative parameter values rejected
- Excessive duration rejected
- Excessive max_samples rejected
- Solver failure returns 500 with diagnostic message
- Response time arrays match state arrays length

### Test Execution Commands (Windows PowerShell)

```powershell
# Run all tests
cd backend
pytest

# Run specific test category
pytest tests/unit/
pytest tests/validation/
pytest tests/integration/

# Run with coverage
pytest --cov=simulation_engine --cov=app --cov-report=term-missing

# Run with verbose output
pytest -v

# Run single test file
pytest tests/validation/test_dc_motor_zero_load.py -v
```

---

## Development Roadmap (Revised)

### Phase 0: Foundation
**Goal:** Set up project structure, dependencies, and development environment.

**Deliverables:**
- ✅ Initialize folder structure
- ⬜ Create simulation_engine package structure
- ⬜ Create backend package structure
- ⬜ Create frontend project (Vite + React + TypeScript)
- ⬜ Install backend dependencies (requirements.txt)
- ⬜ Install frontend dependencies (package.json)
- ⬜ Configure dev tools (Ruff, MyPy, Pytest, ESLint)
- ⬜ Create README.md with setup instructions
- ⬜ Create .gitignore (exclude .venv, node_modules, __pycache__, dist, .pytest_cache, *.db, .env)
- ⬜ Verify dev server startup (backend, frontend)

**Verification:**
```powershell
# Backend
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
# Should see: "Application startup complete."

# Frontend
cd frontend
npm install
npm run dev
# Should see: "Local: http://localhost:5173/"
```

---

### Phase 1: MVP — DC Motor Open-Loop Simulation
**Goal:** End-to-end working simulation from frontend form to plotted results.

**Backend Tasks:**
1. Implement DC motor model (`simulation_engine/models/dc_motor.py`)
   - State-space equations
   - Parameter validation
   - Eigenvalue calculation (optional helper)
2. Implement ODE solver wrapper (`simulation_engine/solvers/ode_solver.py`)
   - `solve_ivp` integration
   - Error handling (solver failure, non-finite values)
   - Result validation
3. Create Pydantic schemas (`backend/app/schemas/simulation.py`)
   - Request: parameters, initial conditions, inputs, config
   - Response: time, states, outputs, solver info, metadata
4. Implement simulation service (`backend/app/services/simulation_service.py`)
   - Orchestrate model creation, solver execution, result formatting
   - Apply computational limits
5. Create API endpoint (`backend/app/api/simulation.py`)
   - `POST /api/v1/simulation/dc-motor/open-loop`
   - Thin handler with validation only
6. Write tests (all categories above)

**Frontend Tasks:**
1. Create API client service (`frontend/src/api/simulation.ts`)
   - Type-safe request/response interfaces
   - Error handling
2. Build parameter form component (`frontend/src/components/forms/DCMotorForm.tsx`)
   - Input fields for R, L, J, b, Kt, Ke
   - Input voltage configuration
   - Load torque configuration
   - Simulation config (duration, solver, tolerances)
   - Client-side validation feedback
3. Build results chart component (`frontend/src/components/charts/TimeDomainChart.tsx`)
   - Plotly wrapper for time-series data
   - Multiple traces (current, speed, torque)
   - Axis labels with units
   - Loading/error/empty states
4. Create simulation page (`frontend/src/pages/SimulationPage.tsx`)
   - Layout with form + chart
   - Request submission
   - Result display with metadata

**Success Criteria:**
- ✅ User can input DC motor parameters
- ✅ Click "Run Simulation"
- ✅ See current and angular speed plotted over time
- ✅ Results match analytical steady-state within 1% tolerance
- ✅ All validation tests pass
- ✅ Zero-input, zero-load, non-zero-load cases validated
- ✅ Solver convergence verified

---

### Phase 2: PID Closed-Loop Control (Future)
**Scope:** Not part of MVP. See PID Controller Design section above.

### Phase 3: Persistence & Experiment Management (Future)
**Scope:** Not part of MVP.

### Phase 4: Additional Models (Future)
**Scope:** Not part of MVP.

### Phase 5: Frequency-Domain Analysis (Future)
**Scope:** Not part of MVP.

---

## Windows Development Environment

**Prerequisites:**
- Python 3.11 or 3.12
- Node.js 20 LTS or later
- PowerShell 7+ (recommended)
- Git

**Virtual Environment Setup:**
```powershell
# Backend
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Verify installation
python -c "import numpy, scipy, fastapi; print('OK')"
```

**Frontend Setup:**
```powershell
cd frontend
npm install
npm run dev
```

**Recommended Workflow (3 terminals):**
```powershell
# Terminal 1: Backend dev server
cd backend
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

# Terminal 2: Frontend dev server
cd frontend
npm run dev

# Terminal 3: Testing and development commands
cd backend
.\.venv\Scripts\Activate.ps1
pytest -v
ruff check .
mypy .
```

**File Watching and Auto-Reload:**
- Backend: `uvicorn --reload` watches .py files
- Frontend: Vite HMR watches .tsx/.ts files

---

## Summary of Revisions

**Architecture Changes:**
1. ✅ Simulation engine is now an independent package (no FastAPI imports)
2. ✅ Backend calls simulation engine through service layer
3. ✅ Clear separation: routes → services → engine → NumPy/SciPy

**PID Implementation (Future Phase 2):**
1. ✅ Documented augmented continuous-time state approach
2. ✅ Included derivative filtering, saturation, anti-windup requirements
3. ✅ Explained why naive RHS integration is incorrect
4. ✅ Provided discrete fixed-step alternative

**DC Motor Analysis:**
1. ✅ Clarified L/R and J/b as uncoupled approximate time constants
2. ✅ Added eigenvalue analysis of coupled state matrix
3. ✅ Preserved original governing equations and sign conventions
4. ✅ Added discriminant analysis for overdamped/underdamped cases

**Numerical Validation:**
1. ✅ Added zero-input test case specification
2. ✅ Added zero-load test case specification
3. ✅ Added non-zero-load test case specification
4. ✅ Added solver convergence test specification
5. ✅ State derivative validation in separate test file
6. ✅ Steady-state analytical comparison with 1% tolerance

**Reliability:**
1. ✅ Explicit computational limits (duration, samples, solver steps)
2. ✅ Error types enumerated (solver failure, non-finite, invalid params)
3. ✅ No fabricated or stale results (fail visibly)
4. ✅ Post-simulation validation checks

**MVP Scope:**
1. ✅ Limited to DC motor open-loop only
2. ✅ No PID, no additional models, no advanced analysis
3. ✅ Single endpoint: `POST /api/v1/simulation/dc-motor/open-loop`
4. ✅ Clear success criteria for Phase 1

---

## Next Steps

This architecture is now ready for review. Upon approval, Phase 0 implementation tasks will be executed to establish the project foundation.

**Awaiting approval to proceed.**
