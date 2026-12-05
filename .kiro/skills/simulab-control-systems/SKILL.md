---
name: simulab-control-systems
description: Implements and reviews control-system models including transfer functions, state-space systems, PID controllers, closed-loop responses, stability, and frequency-domain analysis. Use for control-lab and system-analysis features.
---

# SimuLab Control Systems

## Mission
Implement control-system functionality with explicit conventions, correct mathematics, and reproducible results. Distinguish continuous-time and discrete-time systems throughout the code and UI.

## Before implementation
- Identify whether the model is continuous or discrete.
- State the input/output convention, feedback sign, units, sample time (if discrete), and initial conditions.
- Identify whether the system is SISO or MIMO and whether the requested method supports it.
- Read the existing abstractions and tests; extend them rather than creating duplicate control-system representations.

## Mathematical conventions
- Use `s` for continuous-time Laplace-domain models and `z` for discrete-time models.
- State clearly whether a transfer function is represented by numerator/denominator coefficients, polynomial objects, or another library type.
- For negative feedback, document the loop equation and ensure the implemented sign matches the UI.
- For state-space systems, document `x_dot = A x + B u`, `y = C x + D u` for continuous time; use the corresponding difference equations for discrete time.
- Validate dimensions and properness where required. Reject malformed or unsupported models with useful errors.

## PID implementation
For a parallel-form PID, document the exact equation and units. A common ideal form is:
`u(t) = Kp*e(t) + Ki*integral(e(t)) + Kd*de(t)/dt`

Implementation must:
- Use a documented derivative-filter strategy rather than an unfiltered derivative by default.
- Define integral initialization and reset behavior.
- Define output limits and anti-windup behavior when saturation is enabled.
- Handle derivative kick explicitly; consider derivative-on-measurement where appropriate.
- Make controller sample time explicit for discrete implementations.
- Test P-only, PI, PD, and PID cases separately.
- Ensure zero gains and disabled terms behave as expected.

## Response metrics
For step responses, define the threshold conventions used for:
- Rise time
- Settling time
- Percent overshoot
- Steady-state error
- IAE and ISE

Metrics must handle non-settling, unstable, noisy, or truncated responses without returning misleading finite values. Return an explicit status or null/undefined metric with an explanation where appropriate. Do not hide the metric convention.

## Stability and frequency analysis
- For continuous-time LTI systems, relate asymptotic stability to pole locations in the complex plane; document marginal and unstable cases.
- For discrete-time LTI systems, use the unit-circle criterion.
- Clearly label poles, zeros, gain, phase, frequency units, and logarithmic axes.
- Bode, Nyquist, and root-locus plots must be generated from the actual model, not illustrative hardcoded curves.
- State the assumptions and limitations of each analysis method.
- Do not infer closed-loop stability from an open-loop plot without the required analysis.

## Testing checklist
- Verify known first- and second-order examples.
- Verify a stable and an unstable pole configuration.
- Verify negative-feedback sign and closed-loop denominator.
- Verify PID saturation and anti-windup behavior.
- Verify metric edge cases, including no settling and zero reference.
- Test continuous/discrete mismatches and invalid dimensions.

## UI communication
Always display model type, continuous/discrete status, units, controller form, and relevant assumptions. Use tooltips or concise help text for non-obvious conventions.
