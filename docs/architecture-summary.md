# SimuLab Architecture Summary

## Revised Architecture Overview

This document provides a visual summary of the SimuLab architecture with all requested refinements incorporated.

---

## Layer Separation

```
┌────────────────────────────────────────────────────────────┐
│                     USER INTERFACE                         │
│          React + TypeScript + Vite + Plotly.js             │
│                                                             │
│  - Parameter forms with validation                         │
│  - Interactive time-domain charts                          │
│  - Experiment management (future)                          │
│  - Loading, error, and empty states                        │
└─────────────────────────┬──────────────────────────────────┘
                          │
                          │ HTTP REST API (JSON)
                          │ Request/Response schemas
                          │
┌─────────────────────────▼──────────────────────────────────┐
│                   WEB SERVICE LAYER                        │
│                 FastAPI + Pydantic                         │
│                                                             │
│  Routes (app/api/)                                         │
│    - Thin handlers (validation only)                       │
│    - Request parsing and response formatting               │
│                                                             │
│  Services (app/services/)                                  │
│    - Business logic orchestration                          │
│    - Computational limit enforcement                       │
│    - Result validation and error handling                  │
│                                                             │
│  Schemas (app/schemas/)                                    │
│    - Pydantic request/response models                      │
│    - Validation rules (bounds, units, types)               │
│                                                             │
│  Repository (app/repository/) [Future: Phase 3]            │
│    - Experiment persistence (SQLite)                       │
└─────────────────────────┬──────────────────────────────────┘
                          │
                          │ Function calls (pure Python)
                          │ Type-annotated interfaces
                          │ NO FastAPI dependencies
                          │
┌─────────────────────────▼──────────────────────────────────┐
│              SIMULATION ENGINE PACKAGE                     │
│                  (Independent Package)                     │
│                                                             │
│  Models (simulation_engine/models/)                        │
│    - Abstract base class (base.py)                         │
│    - DC motor state-space model (dc_motor.py)              │
│    - Future: mass-spring-damper, linear systems            │
│                                                             │
│  Solvers (simulation_engine/solvers/)                      │
│    - solve_ivp wrapper (ode_solver.py)                     │
│    - Error handling and result validation                  │
│    - Non-finite value detection                            │
│                                                             │
│  Validation (simulation_engine/validation/)                │
│    - Parameter validation utilities                        │
│    - Physical constraint checking                          │
│                                                             │
│  Types (simulation_engine/types.py)                        │
│    - Dataclasses for parameters, configs, results          │
│    - Type hints for all interfaces                         │
└─────────────────────────┬──────────────────────────────────┘
                          │
                          │ Uses
                          │
┌─────────────────────────▼──────────────────────────────────┐
│              NUMERICAL LIBRARIES                           │
│                  NumPy + SciPy                             │
│                                                             │
│  - scipy.integrate.solve_ivp (ODE integration)             │
│  - numpy arrays (state vectors, time series)               │
│  - scipy.linalg (eigenvalue analysis)                      │
└────────────────────────────────────────────────────────────┘
```

---

## Key Architectural Decisions

### 1. Independence of Simulation Engine
✅ **simulation_engine** is a standalone Python package
✅ Zero dependencies on FastAPI, Pydantic, or web frameworks
✅ Can be imported and used independently (e.g., Jupyter notebooks, CLI scripts)
✅ Backend service layer acts as adapter between web API and engine

### 2. PID Controller Implementation (Future: Phase 2)
✅ **Will NOT use naive RHS function updates**
✅ **Will use augmented continuous-time state vector approach:**
   - Augmented state: `[i, ω, ∫e, D_filtered]ᵀ`
   - Integral and derivative states evolve as proper ODE states
   - Single unified `solve_ivp` call with augmented dynamics
   - Anti-windup: clamp integral state when output saturates
   - Derivative filtering: continuous-time first-order filter

### 3. DC Motor Analysis Enhancements
✅ **Time constants clarified:**
   - `τ_e = L/R` (electrical, approximate)
   - `τ_m = J/b` (mechanical, approximate)
   - Noted as **uncoupled approximations** valid for well-separated dynamics

✅ **Eigenvalue analysis added:**
   - State matrix: `A = [[-R/L, -Ke/L], [Kt/J, -b/J]]`
   - Characteristic equation and discriminant analysis
   - Overdamped vs underdamped classification
   - Stability verification (all eigenvalues in left half-plane)

✅ **Sign conventions preserved:**
   - Positive voltage drives current
   - Positive current produces positive torque
   - Positive speed is counterclockwise
   - Positive load torque opposes motor torque
   - Back-EMF opposes applied voltage

### 4. Numerical Validation Requirements
✅ **Four required test cases:**
   1. **Zero input, zero load:** Decay from non-zero initial conditions
   2. **Zero load, constant voltage:** Steady-state speed validation
   3. **Non-zero load, constant voltage:** Loaded steady-state validation
   4. **Solver convergence:** Tightening tolerances confirms solution stability

✅ **State derivative validation:** Independent verification of `di/dt` and `dω/dt`
✅ **Tolerance specification:** 1% error threshold for steady-state comparison
✅ **Eigenvalue verification:** Confirm negative real parts for stability

### 5. Reliability and Safety
✅ **Explicit computational limits:**
   - `MAX_DURATION_S = 60.0` seconds
   - `MAX_SAMPLES = 100,000` output points
   - `MAX_SOLVER_STEPS = 1,000,000` RHS evaluations
   - `REQUEST_TIMEOUT_S = 30.0` seconds

✅ **Error handling:**
   - `INVALID_PARAMETERS`: Validation failure (negative values, out of range)
   - `SOLVER_FAILURE`: solve_ivp did not converge
   - `NON_FINITE_VALUES`: NaN or inf detected in results
   - `COMPUTATION_LIMIT_EXCEEDED`: Duration or sample count too large

✅ **No fabricated data:**
   - Solver failures return error response, not fake data
   - Non-finite values trigger explicit error
   - All results come from actual solve_ivp output

### 6. MVP Scope Limitation
✅ **Phase 1 MVP includes ONLY:**
   - DC motor open-loop simulation
   - Single API endpoint: `POST /api/v1/simulation/dc-motor/open-loop`
   - Parameter form and time-domain chart
   - All validation tests

✅ **Phase 1 MVP excludes:**
   - ❌ No PID controller (Phase 2)
   - ❌ No other models (Phase 4)
   - ❌ No experiment persistence (Phase 3)
   - ❌ No frequency-domain analysis (Phase 5)

---

## Data Flow: DC Motor Open-Loop Simulation

```
┌─────────────────────────────────────────────────────────────┐
│ 1. USER INPUT (Frontend)                                    │
│    - R, L, J, b, Kt, Ke (parameters)                        │
│    - i(0), ω(0) (initial conditions)                        │
│    - V(t), τ_load(t) (input signals)                        │
│    - Duration, solver, tolerances                           │
└────────────┬────────────────────────────────────────────────┘
             │
             │ Axios POST request
             │
┌────────────▼────────────────────────────────────────────────┐
│ 2. API ROUTE HANDLER (backend/app/api/simulation.py)        │
│    - Parse JSON request body                                │
│    - Pydantic schema validation                             │
│    - Check parameter bounds (all > 0)                       │
│    - Check duration, max_samples limits                     │
└────────────┬────────────────────────────────────────────────┘
             │
             │ Call service function
             │
┌────────────▼────────────────────────────────────────────────┐
│ 3. SIMULATION SERVICE (backend/app/services/)               │
│    - Convert Pydantic schemas to engine types               │
│    - Apply computational limits                             │
│    - Call simulation engine                                 │
│    - Handle exceptions and errors                           │
│    - Format response (success or failure)                   │
└────────────┬────────────────────────────────────────────────┘
             │
             │ Function call
             │
┌────────────▼────────────────────────────────────────────────┐
│ 4. SIMULATION ENGINE (simulation_engine/)                   │
│    a. Create DC motor model instance                        │
│       - Validate parameters (positive, physical)            │
│       - Build state matrix A                                │
│       - Compute eigenvalues (optional diagnostic)           │
│                                                              │
│    b. Define RHS function for solve_ivp                     │
│       - di/dt = -(R/L)·i - (Ke/L)·ω + (1/L)·V              │
│       - dω/dt = (Kt/J)·i - (b/J)·ω - (1/J)·τ_load          │
│                                                              │
│    c. Call scipy.integrate.solve_ivp                        │
│       - Method: RK45 (or user-specified)                    │
│       - t_span: [0, duration]                               │
│       - y0: [i(0), ω(0)]                                    │
│       - rtol, atol: user-specified tolerances               │
│       - dense_output: True                                  │
│                                                              │
│    d. Validate solver result                                │
│       - Check solver.success status                         │
│       - Check for NaN/inf in output arrays                  │
│       - Verify time array monotonicity                      │
│       - Verify array length consistency                     │
│                                                              │
│    e. Compute derived outputs                               │
│       - Torque: τ_motor = Kt·i                              │
│       - Back-EMF: V_bemf = Ke·ω                             │
│                                                              │
│    f. Return result object                                  │
│       - time: ndarray                                       │
│       - states: {current_A, angular_speed_rad_s}            │
│       - outputs: {torque_Nm, back_emf_V}                    │
│       - solver_info: {status, message, nfev, ...}           │
└────────────┬────────────────────────────────────────────────┘
             │
             │ Return result
             │
┌────────────▼────────────────────────────────────────────────┐
│ 5. SERVICE LAYER (backend/app/services/)                    │
│    - Convert engine result to Pydantic response schema      │
│    - Add metadata (timestamp, model version)                │
│    - Return FastAPI JSONResponse                            │
└────────────┬────────────────────────────────────────────────┘
             │
             │ HTTP 200 OK (JSON)
             │
┌────────────▼────────────────────────────────────────────────┐
│ 6. FRONTEND (React component)                               │
│    - Receive JSON response                                  │
│    - Parse time and state arrays                            │
│    - Create Plotly traces:                                  │
│        * Trace 1: time vs current_A                         │
│        * Trace 2: time vs angular_speed_rad_s               │
│    - Render interactive chart with:                         │
│        * Axis labels with units                             │
│        * Legend                                              │
│        * Hover tooltips                                      │
│        * Zoom/pan controls                                   │
│    - Display solver info and metadata                       │
└─────────────────────────────────────────────────────────────┘
```

---

## Testing Pyramid

```
                        ┌──────────────┐
                        │  End-to-End  │  (Future: Playwright)
                        │   Smoke      │  - Full user workflow
                        └──────┬───────┘
                               │
                     ┌─────────▼─────────┐
                     │   Integration     │  (Pytest + httpx)
                     │   API Tests       │  - Request/response validation
                     │                   │  - Error handling
                     └─────────┬─────────┘  - Limit enforcement
                               │
                 ┌─────────────▼─────────────┐
                 │    Numerical Validation   │  (Pytest)
                 │                           │  - Zero input decay
                 │  - Analytical comparison  │  - Zero load steady-state
                 │  - Solver convergence     │  - Non-zero load steady-state
                 │  - Eigenvalue analysis    │  - Convergence study
                 └─────────────┬─────────────┘
                               │
         ┌─────────────────────▼─────────────────────┐
         │              Unit Tests                   │  (Pytest)
         │                                           │
         │  - DC motor state derivatives             │  - Parameter validation
         │  - Eigenvalue calculation                 │  - Zero-denominator detection
         │  - ODE solver wrapper                     │  - Non-finite value detection
         │  - Input signal generation                │  - Array shape validation
         └───────────────────────────────────────────┘
```

**Test Counts for MVP:**
- Unit tests: ~8-10 tests
- Numerical validation: ~5 tests
- API integration: ~6 tests
- **Total:** ~20 tests

**All tests must pass before MVP is considered complete.**

---

## File Organization

### Backend Structure
```
backend/
├── app/                          # FastAPI application
│   ├── api/                     # Route handlers (thin)
│   ├── services/                # Business logic
│   ├── schemas/                 # Pydantic models
│   └── config.py                # Configuration + limits
└── requirements.txt
```

### Engine Structure
```
simulation_engine/               # Independent package
├── models/                      # Dynamic system models
│   ├── base.py                 # Abstract interface
│   └── dc_motor.py             # DC motor implementation
├── solvers/                     # ODE integration
│   └── ode_solver.py           # solve_ivp wrapper
├── validation/                  # Validation utilities
│   └── validators.py
└── types.py                     # Shared type definitions
```

### Test Structure
```
tests/
├── unit/                        # Fast, isolated tests
│   ├── test_dc_motor_model.py
│   ├── test_dc_motor_derivatives.py
│   ├── test_dc_motor_eigenvalues.py
│   └── test_ode_solver.py
├── validation/                  # Numerical accuracy tests
│   ├── test_dc_motor_zero_input.py
│   ├── test_dc_motor_zero_load.py
│   ├── test_dc_motor_nonzero_load.py
│   └── test_solver_convergence.py
└── integration/                 # API endpoint tests
    └── test_simulation_api.py
```

---

## Phase 0 vs Phase 1

### Phase 0: Foundation (This Phase)
**Deliverables:**
- ✅ Folder structure created
- ✅ Dependencies installed (NumPy, SciPy, FastAPI, React, etc.)
- ✅ Dev environment verified (servers start)
- ✅ Placeholder files created
- ✅ Documentation written

**No simulation logic implemented yet.**

### Phase 1: MVP Implementation (Next Phase)
**Deliverables:**
- ✅ DC motor model equations implemented
- ✅ ODE solver wrapper implemented
- ✅ API endpoint implemented
- ✅ Frontend form and chart implemented
- ✅ All validation tests written and passing
- ✅ Steady-state analytical comparison validated

**Fully working DC motor open-loop simulator.**

---

## Approval Checklist

Before proceeding to Phase 0 implementation, confirm:

- ✅ **Architecture:** Four-layer separation (UI → API → Service → Engine → NumPy)
- ✅ **Independence:** Simulation engine has no FastAPI imports
- ✅ **PID approach:** Augmented continuous-time state (not implemented in MVP)
- ✅ **DC motor analysis:** Eigenvalues, time constants, sign conventions documented
- ✅ **Validation tests:** Zero input, zero load, non-zero load, convergence specified
- ✅ **Reliability:** Explicit limits, error types, no fabricated data
- ✅ **MVP scope:** Open-loop DC motor only (no PID, no other models)
- ✅ **Windows dev:** PowerShell commands, .venv activation scripts
- ✅ **Git safety:** .gitignore created, existing skills/config not modified

---

## Next Steps After Approval

1. **Execute Phase 0 tasks** (see `docs/phase0-tasks.md`)
2. **Verify all success criteria met**
3. **Report Phase 0 completion**
4. **Await approval to begin Phase 1 implementation**

---

**This architecture is ready for your approval.**
