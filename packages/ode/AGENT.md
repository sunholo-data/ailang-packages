# sunholo/ode — Agent Guide

Layer 2 pure numerical quadrature and ODE IVP solver package (`[effects] max = []`, zero external package dependencies).

> Requires AILANG >= 1.7.0 (Core-1 `std/math.isFinite`). During local dev `ailang.toml` pins `ailang = ">=1.6.4"`, so `ailang pkg quality --strict .` emits `PUB027` solely for `std/math.isFinite`.

## Import Paths

```ailang
import pkg/sunholo/ode/quad (QuadError, InvalidInterval, InvalidSubdivisions, isValidSubdivisions, isValidEvenSubdivisions, isValidQuadTol, trapezoid, simpson, adaptiveSimpson, gaussLegendre5)
import pkg/sunholo/ode/ivp (OdeStopReason, Completed, MaxStepsReached, StepSizeUnderflow, InvalidOdeConfig, NonFiniteState, OdeConfig, OdeSolution, OdeDenseSolution, defaultOdeConfig, isValidOdeConfig, isValidStepCount, isValidEvalTimes, eulerStep, rk4Step, rk4Solve, rk45DormandPrince, rk45DormandPrinceDense, cubicHermiteStep)
```

## Options Record Pattern

```ailang
let cfg = { defaultOdeConfig() | rtol: 1e-9, atol: 1e-11, maxSteps: 20000 }
```

## Dense Output Pattern (values at requested times, like SciPy's `t_eval`)

```ailang
-- Adaptive DOPRI5 solved once; the state is reported at every requested time,
-- interpolating between the accepted steps (cubic Hermite dense output).
match rk45DormandPrinceDense(f, 0.0, 10.0, y0, [0.0, 0.5, 1.0, 2.0, 5.0, 10.0], cfg) {
  Ok(sol) => { ... }  -- sol.t / sol.y: requested times in input order
  Err(reason) => { ... }
}
```

## Highlights

- **Quadrature (`quad`)**:
  - `trapezoid(f, a, b, n) -> Result[float, QuadError]` — composite trapezoidal rule (`n >= 1`).
  - `simpson(f, a, b, n) -> Result[float, QuadError]` — composite Simpson's rule (even `n >= 2`).
  - `adaptiveSimpson(f, a, b, tol, maxDepth) -> Result[float, QuadError]` — adaptive Simpson with Richardson extrapolation, absolute tolerance. It can miss what its first five samples do not see (a narrow peak, or an oscillation in step with them), so split such intervals; a tolerance below the rounding error of the result cannot be relied on. Between two neighbouring floats it returns `MaxDepthReached`.
  - `gaussLegendre5(f, a, b) -> Result[float, QuadError]` — 5-point Gauss-Legendre rule (exact for polynomials up to degree 9).
- **ODE IVP (`ivp`)**:
  - `eulerStep(f, t, y, h) -> Array[float]` — forward Euler step.
  - `rk4Step(f, t, y, h) -> Array[float]` — classical 4th-order Runge-Kutta step.
  - `rk4Solve(f, t0, tEnd, y0, steps) -> Result[OdeSolution, OdeStopReason]` — fixed-step RK4 trajectory (`steps + 1` points).
  - `rk45DormandPrince(f, t0, tEnd, y0, cfg) -> Result[OdeSolution, OdeStopReason]` — adaptive DOPRI5 with exact Hairer-Nørsett-Wanner tableau, FSAL `k7 -> k1` reuse, RMS scaled error norm, forward and backward integration support.
  - `rk45DormandPrinceDense(f, t0, tEnd, y0, eval, cfg) -> Result[OdeDenseSolution, OdeStopReason]` — the same adaptive DOPRI5 run, evaluated at each caller-requested time in `eval` (SciPy `solve_ivp`'s `t_eval`). Requested times between accepted steps come from the cubic Hermite dense output: the state and its derivative are exact at both ends of every accepted step, interpolation error is O(h^4) per step (the solver itself is 5th order, so at tight tolerances the interpolation error can dominate — tighten `rtol` if you need more). `eval` must be finite, sorted ascending and inside the integration span, either direction of travel (`InvalidOdeConfig` otherwise; `isValidEvalTimes(eval, t0, tEnd)` pre-checks). On an early stop (`MaxStepsReached` / `StepSizeUnderflow`) only the times reached so far are reported. The returned `OdeDenseSolution` holds `t` and `y` (requested times in input order and the interpolated states), `steps`, `rejectedSteps`, `success` and `reason`.
  - `cubicHermiteStep(yPrev, fPrev, yCur, fCur, h, theta) -> Array[float]` — the dense-output kernel on its own: the cubic Hermite interpolant at fractional position `theta` in [0, 1] across one step of (signed) size `h`.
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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [SciPy](https://github.com/scipy/scipy) 1.18.1 | interface modelled on | rtol/atol options and solver scope | SciPy Developers; Enthought, Inc. | [BSD-3-Clause](https://github.com/scipy/scipy/blob/v1.18.1/LICENSE.txt) |
| [deSolve (R)](https://cran.r-project.org/package=deSolve) 1.42 | interface modelled on | Solver scope | Karline Soetaert, Thomas Petzoldt, R. Woodrow Setzer | [GPL-2.0-or-later](https://cran.r-project.org/package=deSolve) |

Publications and standards:

- Dormand, J. R. and Prince, P. J. (1980). A family of embedded Runge-Kutta formulae. Journal of Computational and Applied Mathematics 6(1), 19-26. <https://doi.org/10.1016/0771-050X(80)90013-3> — 5(4) solver.
- Lyness, J. N. (1969). Notes on the adaptive Simpson quadrature routine. Journal of the ACM 16(3), 483-495. <https://doi.org/10.1145/321526.321537> — Adaptive Simpson, as background: the code was written from the formulas, and the paper was not opened.
- Kuncir, G. F. (1962). Algorithm 103: Simpson's rule integrator. Communications of the ACM 5(6), 347. <https://doi.org/10.1145/367766.368179> — Adaptive Simpson, as background: the code was written from the formulas, and the paper was not opened.

Expected values in the tests: formulas the writing agent coded itself in plain Python, not the credited programs; known exact solutions; and SciPy 1.18.1 for `adaptive_test.ail`.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/ode) holds the same list for programs.
