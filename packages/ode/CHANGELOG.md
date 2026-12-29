# Changelog

## 0.3.0

- New dense output for the adaptive solver: `rk45DormandPrinceDense(f, t0, tEnd, y0, eval, cfg)` runs the same adaptive DOPRI5 integration as `rk45DormandPrince` and additionally evaluates the solution at each caller-requested time in `eval` (SciPy `solve_ivp`'s `t_eval`). Requested times that fall between accepted steps come from the cubic Hermite dense output (`cubicHermiteStep`), with the state and its derivative exact at both ends of every accepted step and O(h^4) interpolation error between them — measured data no longer needs the fixed-step `rk4Solve`. Forward and backward integration are both supported; `eval` must be finite, sorted ascending and inside the integration span (checked, `InvalidOdeConfig` otherwise; `isValidEvalTimes` is exported). On an early stop (`MaxStepsReached` / `StepSizeUnderflow`) only the times reached so far are reported. Returns an `OdeDenseSolution` with the requested times and interpolated states, plus the solver's `steps`/`rejectedSteps`/`reason`.
- Refactor: the shared DOPRI5 stepping (six stages, fifth-order solution, embedded error estimate) moved into one `dopriStep` function used by both solvers; `rk45DormandPrince` results are unchanged to the last digit.

## 0.2.0

- `adaptiveSimpson` is rewritten from the formulas in the new module `sunholo/ode/adaptive`: a list of waiting panels in place of recursion, so deep subdivision uses no call stack. Values agree within the tolerance; the last digits can differ from 0.1.0.
- `adaptive_test.ail` holds results printed by SciPy 1.18.1; `tools/compare_scipy.py` in the repository produces them.
- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs, and known exact solutions.

## 0.1.0 (withdrawn)

Initial release of `sunholo/ode`:
- Numerical quadrature (`sunholo/ode/quad`): `trapezoid`, composite `simpson`, `adaptiveSimpson` (with Richardson error estimate), and 5-point `gaussLegendre5`, plus typed `QuadError` ADT and scalar Z3-verifiable helpers.
- ODE IVP solvers (`sunholo/ode/ivp`): `eulerStep`, `rk4Step`, fixed-step `rk4Solve`, and adaptive Dormand-Prince 5(4) `rk45DormandPrince` with FSAL reuse, `defaultOdeConfig()`, `OdeConfig`, `OdeSolution`, and `OdeStopReason`.
- Frozen analytical and Python reference oracle tests (exact degree-9 polynomial, `sin`, `exp(-x^2)`, `1/(1+x^2)`, `log(x)`, exponential decay, harmonic oscillator energy conservation, Van der Pol, Lotka-Volterra Hamiltonian conservation) and property tests.
