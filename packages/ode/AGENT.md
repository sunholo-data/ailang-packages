# sunholo/ode — Agent Guide

Layer 2 pure numerical quadrature and ODE IVP solver package (`[effects] max = []`, zero external package dependencies).

> Requires AILANG >= 1.7.0 (Core-1 `std/math.isFinite`). During local dev `ailang.toml` pins `ailang = ">=1.6.4"`, so `ailang pkg quality --strict .` emits `PUB027` solely for `std/math.isFinite`.

## Import Paths

```ailang
import pkg/sunholo/ode/quad (QuadError, InvalidInterval, InvalidSubdivisions, NonFiniteResult, MaxDepthReached, isValidSubdivisions, isValidEvenSubdivisions, isValidQuadTol, trapezoid, simpson, adaptiveSimpson, gaussLegendre5)
import pkg/sunholo/ode/ivp (OdeStopReason, Completed, MaxStepsReached, StepSizeUnderflow, InvalidOdeConfig, NonFiniteState, OdeConfig, OdeSolution, defaultOdeConfig, isValidOdeConfig, isValidStepCount, eulerStep, rk4Step, rk4Solve, rk45DormandPrince)
```

## Options Record Pattern

```ailang
let cfg = { defaultOdeConfig() | rtol: 1e-9, atol: 1e-11, maxSteps: 20000 }
```

## Highlights

- **Quadrature (`quad`)**:
  - `trapezoid(f, a, b, n) -> Result[float, QuadError]` — composite trapezoidal rule (`n >= 1`).
  - `simpson(f, a, b, n) -> Result[float, QuadError]` — composite Simpson's rule (even `n >= 2`).
  - `adaptiveSimpson(f, a, b, tol, maxDepth) -> Result[float, QuadError]` — recursive adaptive Simpson with Richardson `/15` error control.
  - `gaussLegendre5(f, a, b) -> Result[float, QuadError]` — 5-point Gauss-Legendre rule (exact for polynomials up to degree 9).
- **ODE IVP (`ivp`)**:
  - `eulerStep(f, t, y, h) -> Array[float]` — forward Euler step.
  - `rk4Step(f, t, y, h) -> Array[float]` — classical 4th-order Runge-Kutta step.
  - `rk4Solve(f, t0, tEnd, y0, steps) -> Result[OdeSolution, OdeStopReason]` — fixed-step RK4 trajectory (`steps + 1` points).
  - `rk45DormandPrince(f, t0, tEnd, y0, cfg) -> Result[OdeSolution, OdeStopReason]` — adaptive DOPRI5 with exact Hairer-Nørsett-Wanner tableau, FSAL `k7 -> k1` reuse, RMS scaled error norm, forward and backward integration support.
- Hot vector linear-combination loops are tail-recursive over `Array[float]`. Uses Core-1 `std/math.isFinite`.

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode quad.ail
ailang check --strict-bytecode ivp.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
ailang disasm ivp.ail
```

## Credits & Inspiration

API inspired by `scipy.integrate` (`quad`, `solve_ivp`) and R `deSolve`, implementing Dormand-Prince adaptive RK45 (1980), classical RK4, Euler stepping, adaptive Simpson quadrature, and 5-point Gauss-Legendre quadrature.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
