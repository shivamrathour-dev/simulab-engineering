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
