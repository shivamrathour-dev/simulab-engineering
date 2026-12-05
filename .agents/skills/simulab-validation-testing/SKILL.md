---
name: simulab-validation-testing
description: Creates and audits unit, integration, numerical-validation, and regression tests for SimuLab. Use whenever simulation equations, solvers, controllers, API contracts, persistence, or user-facing workflows change.
---

# SimuLab Validation and Testing

## Mission
Prove behavior with repeatable tests. A passing test suite is evidence for tested cases, not proof that all engineering models are correct.

## Test layers
1. Unit tests: equations, parameter validation, solvers, controllers, metrics, and utility functions.
2. Numerical validation: analytical comparisons, limiting cases, convergence checks, and independently calculated reference values.
3. API integration tests: request validation, response shape, errors, persistence, and limits.
4. Frontend tests: user interactions, loading/error/empty states, form validation, and chart data mapping.
5. End-to-end smoke tests: a user can configure, run, inspect, save, and reload an actual simulation.

## Numerical test practices
- Prefer known analytical solutions for canonical first-order and second-order systems.
- For a DC motor, independently verify the state derivatives and steady-state equations for selected parameter sets.
- Test zero input, zero load, nonzero load, changed inertia, and invalid physical parameters.
- Compare solver outputs against a reference with a justified absolute and relative tolerance.
- Where useful, run a convergence study by tightening tolerances or reducing fixed step size.
- Check that outputs are finite, time is monotonic, array lengths match, and solver status is handled.
- Do not make tests pass by loosening tolerances without explaining why.
- Avoid tests that only assert that a plot exists or that an API returns HTTP 200.

## Controller and analysis tests
- Verify open-loop and closed-loop behavior independently.
- Test stable and unstable examples with known pole locations.
- Test PID terms independently and together.
- Test saturation, anti-windup, derivative filtering, and controller reset behavior.
- Validate metric definitions and edge cases, including unstable/non-settling responses.

## API and persistence tests
- Test missing fields, wrong types, out-of-range values, unsupported solver names, excessive durations, and excessive sample counts.
- Test numerical failure paths and ensure stale results are not returned as current.
- Test experiment save/load round trips, including solver and model metadata.
- Ensure CSV exports preserve column names, units, and enough precision for analysis.

## Frontend tests
- Test that parameter changes reach the API request correctly.
- Test that displayed curves use returned data rather than local mock data.
- Test empty, loading, validation-error, server-error, and numerical-warning states.
- Test that compare mode distinguishes runs and labels them correctly.
- Test keyboard-accessible operation of essential controls.

## Completion gate
Do not mark a feature complete until:
- Relevant tests are added or updated.
- Tests have been run and their actual results reported.
- Formatting, lint, type checks, and build checks pass where configured.
- Known limitations and untested cases are stated.
- No fake result data or hidden fallback behavior remains.

## Reporting format
Report:
- Test commands executed.
- Passed/failed/skipped counts when available.
- Numerical reference and tolerance used.
- Failures and how they were addressed.
- Remaining risks or untested behavior.

Never claim tests passed unless they were actually executed successfully.
