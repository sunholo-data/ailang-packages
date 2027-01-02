# sunholo/optimize — Agent Guide

Layer 2 pure 1D and multivariate numerical optimization package (`[effects] max = []`, zero external package dependencies).

> Requires AILANG >= 1.7.0.

## Import Paths

```ailang
import pkg/sunholo/optimize/config (StopReason, OptConfig, OptResult, defaultOptConfig, isValidConfig, isValidBracket, finiteDiffGrad)
import pkg/sunholo/optimize/opt1d (bisect, brentRoot, newton1d, goldenSection, brentMin)
import pkg/sunholo/optimize/brent (brentRoot, brentMin)  -- the same two functions
import pkg/sunholo/optimize/multivar (nelderMead, gradientDescent, bfgs, bfgsFull, BfgsResult)
import pkg/sunholo/optimize/lstsq (curveFit, FitResult)
```

## Options Record Pattern

```ailang
let cfg = { defaultOptConfig() | tol: 1e-10, gradTol: 1e-8, maxIter: 1000 }
```

## Algorithms

- **`opt1d`**:
  - `bisect(f, a, b, cfg) -> OptResult[float]` — guaranteed bracketing root finder.
  - `brentRoot(f, a, b, cfg) -> OptResult[float]` — Brent's method, ported from SciPy `brentq`. At the iteration limit it returns the point with the smallest |f|.
  - `newton1d(f, df, x0, cfg) -> OptResult[float]` — Newton-Raphson with zero-derivative and non-finite checks.
  - `goldenSection(f, a, b, cfg) -> OptResult[float]` — derivative-free golden-section 1D minimization on `[a, b]`.
  - `brentMin(f, a, b, cfg) -> OptResult[float]` — Brent's bounded minimization, ported from SciPy `minimize_scalar(method="bounded")`.
- **`multivar`**:
  - `nelderMead(f, x0, cfg) -> OptResult[Array[float]]` — derivative-free Nelder-Mead simplex minimization.
  - `gradientDescent(f, x0, gradOpt, cfg) -> OptResult[Array[float]]` — Armijo backtracking gradient descent (`None` uses central finite-difference gradient).
  - `bfgs(f, x0, gradOpt, cfg) -> OptResult[Array[float]]` — quasi-Newton BFGS with inverse Hessian approximation and Armijo backtracking line search (`None` uses central finite-difference gradient).
  - `bfgsFull(f, x0, gradOpt, cfg) -> BfgsResult` — the same search, returning `invHess` too: the final inverse Hessian approximation (flat row-major n x n; the identity if no update was applied). Use it for standard errors at a sum-of-squares optimum, or prefer `curveFit` below.
- **`lstsq`**:
  - `curveFit(model, xs, ys, sigmas, p0, cfg) -> FitResult` — Levenberg-Marquardt least-squares fit of `model(x, p)` to the data, interface modelled on SciPy's `curve_fit`. `model` takes one abscissa and the parameter `Array[float]`; `sigmas` is `None` (unit weights) or `Some([sigma])` (one sigma per point, residuals and Jacobian scaled by `1/sigma`). The result carries the fitted parameters `p`, chi-square `fx`, and `covariance` — flat row-major (n x n) `(J^T W J)^-1 * s^2` with `s^2 = fx / (m - n)` (SciPy's `absolute_sigma=False`); standard errors are `sqrt(covariance[j][j])`. `covariance` is `None` when `m <= n` or the normal matrix is singular. Requires `length(xs) == length(ys) >= n` and `sigmas` (if given) of the same length.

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
| [SciPy](https://github.com/scipy/scipy) 1.18.1 | ported from | brentRoot from scipy/optimize/Zeros/brentq.c and brentMin from _minimize_scalar_bounded in scipy/optimize/_optimize.py; changes are listed at the top of brent.ail | SciPy Developers; Enthought, Inc.; brentq.c by Charles Harris; optimize.py by Travis E. Oliphant | [BSD-3-Clause](https://github.com/scipy/scipy/blob/v1.18.1/LICENSE.txt) |
| [SciPy](https://github.com/scipy/scipy) 1.18.1 | interface modelled on | Scope and result fields of scipy.optimize; Nelder-Mead starting step sizes; curveFit's model/sigmas/pcov interface (scipy.optimize.curve_fit, absolute_sigma=False covariance scaling) | SciPy Developers; Enthought, Inc. | [BSD-3-Clause](https://github.com/scipy/scipy/blob/v1.18.1/LICENSE.txt) |
| [R](https://www.r-project.org/) 4.6.2 | interface modelled on | Scope of optim and uniroot | The R Core Team and contributors worldwide | [GPL-2.0-only OR GPL-3.0-only](https://www.r-project.org/Licenses/) |

Publications and standards:

- Brent, R. P. (1973). Algorithms for Minimization without Derivatives. Prentice-Hall. <https://maths-people.anu.edu.au/~brent/pub/pub011.html> — Root finding and one-dimensional minimisation.
- Nelder, J. A. and Mead, R. (1965). A simplex method for function minimization. The Computer Journal 7(4), 308-313. <https://doi.org/10.1093/comjnl/7.4.308> — Nelder-Mead simplex.
- Armijo, L. (1966). Minimization of functions having Lipschitz continuous first partial derivatives. Pacific Journal of Mathematics 16(1), 1-3. <https://doi.org/10.2140/pjm.1966.16.1> — Backtracking line search.
- Marquardt, D. W. (1963). An Algorithm for Least-Squares Estimation of Nonlinear Parameters. Journal of the Society for Industrial and Applied Mathematics 11(2), 431-441. <https://doi.org/10.1137/0111030> — Levenberg-Marquardt damping in curveFit.

Expected values in the tests: SciPy 1.18.1, run for `brent_test.ail`; elsewhere formulas the writing agent coded itself in plain Python.

AI agents wrote this code. `brent.ail` was ported with the SciPy source open. For the rest, the saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/optimize) holds the same list for programs.

## Third-party notices

### SciPy (`brent.ail`)

```text
Copyright (c) 2001-2002 Enthought, Inc. 2003, SciPy Developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above
   copyright notice, this list of conditions and the following
   disclaimer in the documentation and/or other materials provided
   with the distribution.

3. Neither the name of the copyright holder nor the names of its
   contributors may be used to endorse or promote products derived
   from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

Header of `scipy/optimize/_optimize.py`:

```text
******NOTICE***************
optimize.py module by Travis E. Oliphant

You may copy and use this module as you see fit with no
guarantee implied provided you keep this notice in all copies.
*****END NOTICE************
```
