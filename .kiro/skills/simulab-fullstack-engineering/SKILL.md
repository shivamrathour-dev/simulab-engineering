---
name: simulab-fullstack-engineering
description: Builds and maintains SimuLab's React TypeScript frontend, FastAPI backend, API contracts, data flow, persistence, and interactive engineering-workstation UI. Use when implementing end-to-end application features.
---

# SimuLab Full-Stack Engineering

## Product context
SimuLab is an open-source engineering simulation and analysis studio. It is not a claimed replacement for MATLAB or Simulink. Prefer a small, correct, documented vertical slice over broad unfinished features.

## Architecture boundaries
- Frontend: React + TypeScript + Vite.
- Backend: Python + FastAPI + Pydantic.
- Numerical domain logic: independent simulation-engine modules, not embedded in route handlers or React components.
- Persistence: SQLite initially, accessed through a repository/service layer.
- Charts: Plotly or the existing project chart abstraction.
- Keep API schemas, domain models, and UI view models distinct where their responsibilities differ.

## Backend rules
- Keep route handlers thin: parse/validate request, call a service, map result to response.
- Put mathematical work in the simulation engine, not in API endpoints.
- Use Pydantic request/response schemas with explicit constraints and units.
- Return consistent error responses with actionable messages; do not expose stack traces or secrets.
- Add request limits for simulation duration, sample count, and computational workload.
- Never execute arbitrary user-provided Python, shell commands, or serialized code.
- Keep blocking/long-running work from freezing the API event loop; choose an appropriate execution strategy when needed.
- Version API contracts deliberately and document breaking changes.

## Frontend rules
- Use strict TypeScript; avoid `any` unless justified and isolated.
- Keep API access in service modules, not scattered through components.
- Keep reusable UI components separate from page-level orchestration.
- Provide loading, empty, success, and error states.
- Every visible control must work or be explicitly marked disabled/coming soon.
- Do not use fake, random, or hardcoded simulation output in product flows.
- Preserve numerical precision in data passed to charts; format only labels/tooltips.
- Charts must support useful axis labels, units, legends, hover inspection, and empty/error states.
- Make layouts usable at laptop and smaller widths; avoid overflow in parameter panels and plots.
- Use accessible labels, keyboard focus, and adequate contrast.

## Data and API contract
For each endpoint:
1. Define request and response schemas.
2. Validate units, bounds, required fields, and incompatible options.
3. Define success, validation-error, and numerical-failure behavior.
4. Add backend tests and frontend integration coverage.
5. Document the endpoint and provide a representative request/response example.

For saved experiments, preserve enough metadata to reproduce a run: model identifier/version, parameters, input definition, initial conditions, duration, solver method, tolerances, sample settings, controller configuration, software version, and result data or a durable result reference.

## Engineering workflow
1. Inspect existing code and project conventions before editing.
2. Propose a concise implementation plan and list files to change.
3. Implement one vertical slice at a time.
4. Run relevant tests, lint/type checks, and build commands.
5. Summarize changed files, commands run, results, and known gaps.
6. Update docs when behavior, API, setup, or configuration changes.

## Security and reliability
- Never commit `.env`, API keys, credentials, private datasets, or local database files unless explicitly intended and sanitized.
- Validate all client input on the server.
- Use parameterized database operations and safe serialization.
- Set reasonable CORS origins for local development; do not use permissive production defaults.
- Log useful diagnostics without leaking secrets or sensitive request data.

## Scope control
For MVP, prioritize:
1. DC motor simulation with speed/current outputs.
2. Mass-spring-damper and first-/second-order models.
3. Interactive response plots.
4. PID closed-loop simulation and clearly defined metrics.
5. Save/reload and CSV export.

Do not scaffold every planned module before the first complete simulation workflow works.
