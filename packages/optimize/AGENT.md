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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [SciPy](https://github.com/scipy/scipy) 1.18.1 | interface modelled on | Scope and result fields of scipy.optimize; Nelder-Mead starting step sizes | SciPy Developers; Enthought, Inc. | [BSD-3-Clause](https://github.com/scipy/scipy/blob/v1.18.1/LICENSE.txt) |
| [R](https://www.r-project.org/) 4.6.2 | interface modelled on | Scope of optim and uniroot | The R Core Team and contributors worldwide | [GPL-2.0-only OR GPL-3.0-only](https://www.r-project.org/Licenses/) |

Publications and standards:

- Brent, R. P. (1973). Algorithms for Minimization without Derivatives. Prentice-Hall. <https://maths-people.anu.edu.au/~brent/pub/pub011.html> — Root finding and one-dimensional minimisation.
- Nelder, J. A. and Mead, R. (1965). A simplex method for function minimization. The Computer Journal 7(4), 308-313. <https://doi.org/10.1093/comjnl/7.4.308> — Nelder-Mead simplex.
- Armijo, L. (1966). Minimization of functions having Lipschitz continuous first partial derivatives. Pacific Journal of Mathematics 16(1), 1-3. <https://doi.org/10.2140/pjm.1966.16.1> — Backtracking line search.

The review of sources for the root-finding and one-dimensional minimisation functions is not finished, so this list may be incomplete.

Expected values in the tests: formulas the writing agent coded itself in plain Python, not the credited programs.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/optimize) holds the same list for programs.
