# sunholo/glm — Agent Guide

Layer 2 pure linear and generalized linear models package built on `sunholo/ndarray`, `sunholo/linalg`, and `sunholo/special_math` (`[effects] max = []`).

> Requires AILANG >= 1.7.0 (Core-1 `std/math.{isFinite, lgamma}` and `sunholo/special_math`). During local dev `ailang.toml` pins `ailang = ">=1.6.4"`, so `ailang pkg quality --no-run --strict .` emits `PUB027` solely for Core-1 `std/math` symbols. Also note `PUB015` for unpublished local path deps (run `_smoke.ail` directly via `ailang run --entry main _smoke.ail`).

## Import Paths

```ailang
import pkg/sunholo/glm/types (GlmError, GlmFamily, Gaussian, Binomial, Poisson, GlmSummary, sigmoid, isValidPenalty, isValidGlmTol, isPositiveMaxIter, predictLinear, predictProb, predictCount)
import pkg/sunholo/glm/fit (fitOls, fitWls, fitRidge, fitLasso, fitLogistic, fitPoisson)
```

## Notes on Conventions

- Design matrix `x` is supplied directly (include a leading column of `1.0`s for an intercept).
- `fitOls` and `fitWls` solve via Householder QR (`sunholo/linalg/decomp.leastSquares`) and compute two-sided Student-t p-values via `sunholo/special_math/gamma.incBeta`.
- `fitRidge` solves `(X^T X + alpha * I_p) beta = X^T y` and computes sandwich standard errors.
- `fitLasso` minimizes `(1/(2n)) ||y - X beta||_2^2 + alpha * ||beta||_1` via cyclic coordinate descent (matching `sklearn.linear_model.Lasso(fit_intercept=False)`). Because L1 penalties have no closed-form OLS standard errors, `stdErrors`/`testStats` are `0.0` and `pValues` are `1.0` (placeholders; inspect `coefs` directly).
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

## Credits & Inspiration

Model APIs and tidy `GlmSummary` outputs inspired by Python `statsmodels`, `scikit-learn` (`linear_model`), R `stats::glm`/`stats::lm`, and R `broom` (OLS, WLS, Ridge, Lasso coordinate descent, and Logistic/Poisson IRLS).

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
