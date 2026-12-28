# sunholo/optimize — Agent Guide

Layer 2 pure 1D and multivariate numerical optimization package (`[effects] max = []`, zero external package dependencies).

> Requires AILANG >= 1.7.0 (Core-1 `std/math.isFinite`). During local dev `ailang.toml` pins `ailang = ">=1.6.4"`, so `ailang pkg quality --strict .` emits `PUB027` solely for `std/math.isFinite`.

## Import Paths

```ailang
import pkg/sunholo/optimize/config (StopReason, OptConfig, OptResult, defaultOptConfig, isValidConfig, isValidBracket, finiteDiffGrad)
import pkg/sunholo/optimize/opt1d (bisect, brentRoot, newton1d, goldenSection, brentMin)
import pkg/sunholo/optimize/multivar (nelderMead, gradientDescent, bfgs)
```

## Options Record Pattern

```ailang
let cfg = { defaultOptConfig() | tol: 1e-10, gradTol: 1e-8, maxIter: 1000 }
```

## Algorithms

- **`opt1d`**:
  - `bisect(f, a, b, cfg) -> OptResult[float]` — guaranteed bracketing root finder.
  - `brentRoot(f, a, b, cfg) -> OptResult[float]` — Brent's method (inverse quadratic interpolation + secant + bisection safeguard).
  - `newton1d(f, df, x0, cfg) -> OptResult[float]` — Newton-Raphson with zero-derivative and non-finite checks.
  - `goldenSection(f, a, b, cfg) -> OptResult[float]` — derivative-free golden-section 1D minimization on `[a, b]`.
  - `brentMin(f, a, b, cfg) -> OptResult[float]` — Brent's 1D minimization (parabolic interpolation + golden section fallback).
- **`multivar`**:
  - `nelderMead(f, x0, cfg) -> OptResult[Array[float]]` — derivative-free Nelder-Mead simplex minimization.
  - `gradientDescent(f, x0, gradOpt, cfg) -> OptResult[Array[float]]` — Armijo backtracking gradient descent (`None` uses central finite-difference gradient).
  - `bfgs(f, x0, gradOpt, cfg) -> OptResult[Array[float]]` — quasi-Newton BFGS with inverse Hessian approximation and Armijo backtracking line search (`None` uses central finite-difference gradient).

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode config.ail
ailang check --strict-bytecode opt1d.ail
ailang check --strict-bytecode multivar.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
ailang disasm multivar.ail
```

## Credits & Inspiration

API inspired by `scipy.optimize` and R `stats::optim`/`stats::uniroot`, implementing classical methods including Brent's root-finding and minimization (1973), Newton-Raphson, golden-section search, Nelder-Mead simplex (1965), gradient descent, and BFGS quasi-Newton optimization.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
