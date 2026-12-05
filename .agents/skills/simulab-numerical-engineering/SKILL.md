---
name: simulab-numerical-engineering
description: Designs and implements mathematically correct engineering simulation models, ODE solvers, numerical integration, units, tolerances, and analytical validation. Use when changing the simulation engine or engineering model equations.
---

# SimuLab Numerical Engineering

## Mission
Build trustworthy engineering simulations. Mathematical correctness, traceability, and explicit limitations take priority over feature count or visual polish.

## Required workflow
1. Read the relevant model, solver, schema, and tests before editing.
2. Write down the governing equations, state variables, inputs, outputs, parameter units, and sign conventions.
3. Check dimensional consistency before implementation.
4. Separate model equations from solver orchestration, API code, and UI code.
5. Add or update tests before declaring the change complete.
6. Report assumptions, solver settings, validation method, and known limitations.

## Numerical rules
- Use `scipy.integrate.solve_ivp` for initial continuous-time ODE simulation unless the project has a documented reason to use another method.
- Make solver method, `rtol`, `atol`, evaluation interval, and maximum step explicit and configurable where appropriate.
- Never silently replace a failed integration with fabricated, random, or stale data.
- Check solver success, finite values, output dimensions, and physically meaningful parameter ranges.
- Handle singularities, zero denominators, invalid initial conditions, and excessively large simulation requests.
- Do not label a system stable merely because the numerical solver returned successfully.
- Preserve units in names, schemas, labels, and documentation. Use SI units internally unless a documented conversion layer is added.
- Avoid rounding values inside the computation pipeline; round only for presentation.
- Do not silently clamp user parameters or alter equations to make plots look plausible.

## Model implementation contract
Each model should expose:
- A documented parameter schema with names, units, defaults, and valid ranges.
- A state definition and initial-condition schema.
- A pure right-hand-side function or equivalent deterministic model interface.
- Input/load signal handling with documented sign conventions.
- Output names and units.
- Validation for invalid parameter combinations.

## DC motor reference model
For the armature-controlled DC motor, use the documented convention:
- Electrical: `V = L * di/dt + R*i + Ke*omega`
- Mechanical: `J * domega/dt + b*omega = Kt*i - tau_load`

A natural state is `[current_A, angular_speed_rad_s]`.
Therefore:
- `di/dt = (V - R*i - Ke*omega) / L`
- `domega/dt = (Kt*i - b*omega - tau_load) / J`

Document whether `Kt` and `Ke` are assumed numerically equal; do not assume this without stating the SI-unit convention. Define positive motor voltage, positive rotation, and positive opposing load torque consistently.

## Validation expectations
- Test dimensions, initial conditions, parameter validation, and invalid inputs.
- Compare against an analytical solution or independently derived steady-state result when available.
- Include limiting cases, such as zero load, zero input, and changed inertia/friction.
- Use tolerances justified by the solver and test case; do not assert arbitrary exact floating-point equality.
- Record the solver and tolerances with saved experiment metadata.
- If no analytical reference is available, explain the independent validation strategy.

## Output discipline
When completing a numerical change, summarize:
1. Equations and sign convention.
2. Units and assumptions.
3. Solver and tolerances.
4. Tests run and their results.
5. Remaining numerical limitations.

Never invent benchmark results or claim research-grade accuracy without evidence.
