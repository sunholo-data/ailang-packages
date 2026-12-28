# Changelog

## 0.1.0

Initial release of `sunholo/ode`:
- Numerical quadrature (`sunholo/ode/quad`): `trapezoid`, composite `simpson`, `adaptiveSimpson` (with Richardson error estimate), and 5-point `gaussLegendre5`, plus typed `QuadError` ADT and scalar Z3-verifiable helpers.
- ODE IVP solvers (`sunholo/ode/ivp`): `eulerStep`, `rk4Step`, fixed-step `rk4Solve`, and adaptive Dormand-Prince 5(4) `rk45DormandPrince` with FSAL reuse, `defaultOdeConfig()`, `OdeConfig`, `OdeSolution`, and `OdeStopReason`.
- Frozen analytical and Python reference oracle tests (exact degree-9 polynomial, `sin`, `exp(-x^2)`, `1/(1+x^2)`, `log(x)`, exponential decay, harmonic oscillator energy conservation, Van der Pol, Lotka-Volterra Hamiltonian conservation) and property tests.
