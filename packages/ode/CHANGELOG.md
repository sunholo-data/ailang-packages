# Changelog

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
