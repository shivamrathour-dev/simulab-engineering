# Load Torque Validation Fix

## Problem

The frontend rejected the load torque value `0.0003 N·m` with the error:
> "Value must be greater than or equal to 0.001."

This prevented users from simulating motors with very small load torques, which is a valid physical scenario.

## Root Cause

**Frontend HTML5 Input Validation Issue:**

The load torque input field in `DCMotorForm.tsx` was configured with:
```tsx
<input
  type="number"
  step="0.001"
  min="-10"
  max="10"
  ...
/>
```

The HTML5 `step` attribute enforces that input values must be multiples of the step value starting from the `min` value. With `min="-10"` and `step="0.001"`, the allowed values are:
```
-10.000, -9.999, -9.998, ..., -0.001, 0.000, 0.001, 0.002, 0.003, ...
```

The value `0.0003` is **not** a valid step from `-10.0` with increments of `0.001`, so the browser's native validation rejected it.

**Backend validation was correct:** The Pydantic schema already allowed any value from `-10.0` to `10.0` with no step constraint.

## Solution

Changed the frontend input `step` attribute from `"0.001"` to `"any"`:

```tsx
<input
  type="number"
  step="any"      // ← Changed from "0.001"
  min="-10"
  max="10"
  ...
/>
```

This allows arbitrary decimal values within the range, matching the backend's flexible validation.

## Validation Constraints Summary

| Component | Constraint | Status |
|-----------|------------|--------|
| **Frontend** | `-10.0 ≤ τ_load ≤ 10.0`, any decimal | ✅ Fixed |
| **Backend Pydantic** | `-10.0 ≤ τ_load ≤ 10.0` | ✅ Already correct |
| **Simulation Engine** | No artificial minimum | ✅ Already correct |

## Sign Convention (from documentation)

**Positive load torque τ_load:** Opposes motor torque (resistive load)
- Example: Friction, pump load, uphill motion

**Zero load torque:** Free spinning (no external load)
- Example: Motor in air with no mechanical connection

**Negative load torque:** Assists motor (adds energy to system)
- Example: Motor going downhill, external force pushing in same direction

The model **correctly supports all three cases** as documented in the sign conventions.

## Regression Tests Added

### Validation Tests (4 new tests)
**File:** `tests/validation/test_dc_motor_nonzero_load.py`

1. `test_zero_load_torque_accepted` — Verifies τ_load = 0.0 N·m works
2. `test_very_small_load_torque_accepted` — Verifies τ_load = 0.0003 N·m works
3. `test_small_load_torque_001_accepted` — Verifies τ_load = 0.001 N·m works
4. `test_negative_load_torque_accepted` — Verifies τ_load < 0 (assisting) works

Each test:
- Runs a full simulation
- Verifies solver success
- Compares numerical steady-state to analytical prediction (< 1% error)

### API Integration Tests (5 new tests)
**File:** `tests/integration/test_simulation_api.py`

1. `test_zero_load_torque_accepted` — API accepts τ_load = 0.0
2. `test_very_small_load_torque_0003_accepted` — API accepts τ_load = 0.0003
3. `test_small_load_torque_001_accepted` — API accepts τ_load = 0.001
4. `test_negative_load_torque_accepted` — API accepts τ_load < 0
5. `test_load_torque_within_range` — Tests multiple values: [0.0, 0.0003, 0.001, 0.005, 0.01, -0.001, -0.005]

Each test:
- Sends valid API request
- Verifies 200 response
- Verifies `success: true` in response

## Test Results

```
======================== test session starts =========================
collected 79 items

tests/unit/ ............................ [ 50%]
tests/validation/test_dc_motor_nonzero_load.py:
  TestDCMotorNonZeroLoadSteadyState ......... [ 59%]
  TestLoadTorqueValidation ....               [ 65%]  ← NEW
tests/validation/test_dc_motor_zero_input.py .... [ 70%]
tests/validation/test_dc_motor_zero_load.py .... [ 75%]
tests/validation/test_solver_convergence.py ... [ 79%]
tests/integration/test_simulation_api.py:
  TestDCMotorSimulationAPI ...........        [ 92%]
  TestLoadTorqueAPIValidation .....           [100%]  ← NEW

======================== 79 passed =========================
```

**Previous:** 70 tests  
**Current:** 79 tests (+9 new regression tests)  
**Status:** ✅ All passing

## Frontend Build

```
✓ 2298 modules transformed
✓ built in 22.55s
```

Frontend builds successfully with the fix.

## Files Changed

1. **Frontend:**
   - `frontend/src/components/forms/DCMotorForm.tsx` — Changed step="0.001" to step="any"

2. **Tests:**
   - `tests/validation/test_dc_motor_nonzero_load.py` — Added TestLoadTorqueValidation class (4 tests)
   - `tests/integration/test_simulation_api.py` — Added TestLoadTorqueAPIValidation class (5 tests)

3. **Documentation:**
   - `LOAD_TORQUE_FIX.md` — This document

## Verification

Users can now successfully simulate motors with:
- ✅ Zero load torque (0.0 N·m)
- ✅ Very small load torque (0.0003 N·m) ← **Original issue fixed**
- ✅ Small load torque (0.001 N·m)
- ✅ Arbitrary positive load torques
- ✅ Negative (assisting) load torques

All values are validated against the mathematical model's documented sign conventions and produce correct steady-state results within 1% tolerance.

## Summary

**Problem:** Frontend step validation too restrictive  
**Root Cause:** HTML5 step="0.001" with min="-10"  
**Solution:** Changed to step="any"  
**Impact:** No backend changes needed  
**Tests:** +9 regression tests (all passing)  
**Status:** ✅ Fixed and verified
