# sunholo/glm — Agent Guide

Layer 2 pure linear and generalized linear models package built on `sunholo/ndarray`, `sunholo/linalg`, and `sunholo/special_math` (`[effects] max = []`).

> Requires AILANG >= 1.7.0 (`std/array` bulk operations and Core-1 `std/math`), declared in `ailang.toml`. Note `PUB015` when staging smoke checks with unpublished local path deps (run `_smoke.ail` directly via `ailang run --entry main _smoke.ail`).

## Import Paths

```ailang
import pkg/sunholo/glm/types (GlmError, GlmFamily, Gaussian, Binomial, Poisson, GlmSummary, sigmoid, isValidPenalty, isValidGlmTol, isPositiveMaxIter, predictLinear, predictProb, predictCount)
import pkg/sunholo/glm/fit (fitOls, fitWls, fitRidge, fitLasso, fitLogistic, fitPoisson)
```

## Notes on Conventions

- Design matrix `x` is supplied directly (include a leading column of `1.0`s for an intercept).
- `fitOls` and `fitWls` solve via Householder QR (`sunholo/linalg/decomp.leastSquares`) and compute two-sided Student-t p-values via `sunholo/special_math/gamma.incBeta`.
- `fitRidge` solves `(X^T X + alpha * I_p) beta = X^T y` and computes sandwich standard errors.
- `fitLasso` minimizes `(1/(2n)) ||y - X beta||_2^2 + alpha * ||beta||_1` via cyclic coordinate descent (the objective of `sklearn.linear_model.Lasso(fit_intercept=False)`). Because L1 penalties have no closed-form OLS standard errors, `stdErrors`/`testStats` are `0.0` and `pValues` are `1.0` (placeholders; inspect `coefs` directly).
- `fitLogistic` and `fitPoisson` run Iteratively Reweighted Least Squares (IRLS) with Wald z-statistics, two-sided normal p-values (`sunholo/special_math/normal.normalCdf`), exact log-likelihood AIC/BIC (`lgamma` for Poisson), deviance, and pseudo-R^2 (`1 - dev / dev_null`).

## Validation

```sh
ailang lock
ailang check --package .
ailang check --strict-bytecode types.ail
ailang check --strict-bytecode fit.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --no-run --strict .
HOME=/tmp ailang pkg tree
ailang disasm --relax-modules fit.ail
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [statsmodels](https://github.com/statsmodels/statsmodels) 0.15.0 | interface modelled on | Summary fields | statsmodels Developers | [BSD-3-Clause](https://github.com/statsmodels/statsmodels/blob/v0.15.0/LICENSE.txt) |
| [scikit-learn](https://github.com/scikit-learn/scikit-learn) 1.10.0 | interface modelled on | Ridge and lasso alpha; lasso objective scaling | The scikit-learn developers | [BSD-3-Clause](https://github.com/scikit-learn/scikit-learn/blob/1.10.0/COPYING) |
| [R](https://www.r-project.org/) 4.6.2 | interface modelled on | Families and deviance output | The R Core Team and contributors worldwide | [GPL-2.0-only OR GPL-3.0-only](https://www.r-project.org/Licenses/) |
| [broom (R)](https://cran.r-project.org/package=broom) 1.0.13 | interface modelled on | Tidy summary fields | David Robinson, Alex Hayes, Simon Couch | [MIT](https://cran.r-project.org/package=broom) |

Publications and standards:

- Nelder, J. A. and Wedderburn, R. W. M. (1972). Generalized linear models. Journal of the Royal Statistical Society Series A 135(3), 370-384. <https://doi.org/10.2307/2344614> — Iteratively reweighted least squares.
- Friedman, J., Hastie, T. and Tibshirani, R. (2010). Regularization paths for generalized linear models via coordinate descent. Journal of Statistical Software 33(1), 1-22. <https://doi.org/10.18637/jss.v033.i01> — Lasso coordinate descent.

Expected values in the tests: formulas the writing agent coded itself in plain Python, not the credited programs.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/glm) holds the same list for programs.
