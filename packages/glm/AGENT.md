# sunholo/glm — Agent Guide

Layer 2 pure linear and generalized linear models package built on `sunholo/ndarray` and `sunholo/linalg` (`[effects] max = []`).

> Requires AILANG >= 1.7.0 (`std/array` bulk operations and Core-1 `std/math`), declared in `ailang.toml`. Note `PUB015` when staging smoke checks with unpublished local path deps (run `_smoke.ail` directly via `ailang run --entry main _smoke.ail`).

## Import Paths

```ailang
import pkg/sunholo/glm/types (GlmError, GlmFamily, Gaussian, Binomial, Poisson, GlmSummary, sigmoid, isValidPenalty, isValidGlmTol, isPositiveMaxIter, predictLinear, predictProb, predictCount)
import pkg/sunholo/glm/fit (fitOls, fitWls, fitRidge, fitLasso, fitLogistic, fitPoisson, predictOls)
```

## Notes on Conventions

- Design matrix `x` is supplied directly (include a leading column of `1.0`s for an intercept).
- `fitOls` and `fitWls` solve via Householder QR (`sunholo/linalg/decomp.leastSquares`) and compute two-sided Student-t p-values on `n - p` degrees of freedom.
- AIC and BIC of `fitOls`, `fitWls` and `fitRidge` count the error variance as a parameter: `k = p + 1`. statsmodels does not, so its AIC is lower by 2 and its BIC by `log(n)`. Compare models from one program only.
- `fitWls` takes `weights` as proportional to `1 / variance`. A row with weight 0 makes AIC and BIC infinite, as in statsmodels: leave the row out instead.
- `fitRidge` solves `(X^T X + alpha * I_p) beta = X^T y` and computes sandwich standard errors.
- `fitLasso` minimizes `(1/(2n)) ||y - X beta||_2^2 + alpha * ||beta||_1` via cyclic coordinate descent (the objective of `sklearn.linear_model.Lasso(fit_intercept=False)`). Because L1 penalties have no closed-form OLS standard errors, `stdErrors`/`testStats` are `0.0` and `pValues` are `1.0` (placeholders; inspect `coefs` directly).
- `fitLogistic` and `fitPoisson` run Iteratively Reweighted Least Squares (IRLS) with Wald z-statistics, two-sided normal p-values (`erfc` from `std/math`), exact log-likelihood AIC/BIC (`lgamma` for Poisson), deviance, and pseudo-R^2 (`1 - dev / dev_null`).
- Very small p-values keep their digits: neither test subtracts from 1. Compared with SciPy 1.18.0, the largest relative difference seen in random tests was about 6e-13, for p-values from 1 down to 1e-305 and 2 to 10^7 degrees of freedom. At 1 degree of freedom the results match the exact formula `1 - (2/pi) atan(t)` to 1e-15, while SciPy differs from it by up to 2e-11 for very small |t|. SciPy also returns 0 for |t| above about 1e154, even if the p-value is not that small. The time per p-value does not grow with the degrees of freedom.

## Predictions with intervals

`predictOls(x, y, newX, level) -> Result[[OlsPrediction], GlmError]` fits least squares to `x` and `y` and predicts each row of `newX`. Each `OlsPrediction` has:

- `fit` and `stdError`: the predicted mean and its standard error.
- `meanLower`, `meanUpper`: the confidence interval of the mean for such rows.
- `lower`, `upper`: the prediction interval for one new outcome. It is wider; use it to say where a single case will fall.

```ailang
match predictOls(x, y, newX, 0.95) {
  Ok(ps) => map(\p. (p.lower, p.fit, p.upper), ps),
  Err(_) => []
}
```

The intervals assume independent, normal errors of equal size. They match `get_prediction(newX).summary_frame()` in statsmodels 0.15.0. For the mean alone, use `predictLinear(newX, coefs)`.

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
| [statsmodels](https://github.com/statsmodels/statsmodels) 0.15.0 | answers checked against | AIC and BIC of weighted fits; intervals of `predictOls` | statsmodels Developers | [BSD-3-Clause](https://github.com/statsmodels/statsmodels/blob/v0.15.0/LICENSE.txt) |
| [scikit-learn](https://github.com/scikit-learn/scikit-learn) 1.10.0 | interface modelled on | Ridge and lasso alpha; lasso objective scaling | The scikit-learn developers | [BSD-3-Clause](https://github.com/scikit-learn/scikit-learn/blob/1.10.0/COPYING) |
| [R](https://www.r-project.org/) 4.6.2 | interface modelled on | Families and deviance output | The R Core Team and contributors worldwide | [GPL-2.0-only OR GPL-3.0-only](https://www.r-project.org/Licenses/) |
| [broom (R)](https://cran.r-project.org/package=broom) 1.0.13 | interface modelled on | Tidy summary fields | David Robinson, Alex Hayes, Simon Couch | [MIT](https://cran.r-project.org/package=broom) |
| [SciPy](https://github.com/scipy/scipy) 1.18.0 | answers checked against | Student-t and normal p-values, through `scipy.stats` | SciPy Developers; Enthought, Inc. | [BSD-3-Clause](https://github.com/scipy/scipy/blob/v1.18.0/LICENSE.txt) |
| [mpmath](https://github.com/mpmath/mpmath) 1.3.0 | answers checked against | Student-t p-values, by numerical integration at 30 digits; normal p-values, through `erfc` | Fredrik Johansson and mpmath contributors | [BSD-3-Clause](https://github.com/mpmath/mpmath/blob/1.3.0/LICENSE) |

Publications and standards:

- Nelder, J. A. and Wedderburn, R. W. M. (1972). Generalized linear models. Journal of the Royal Statistical Society Series A 135(3), 370-384. <https://doi.org/10.2307/2344614> — Iteratively reweighted least squares.
- Friedman, J., Hastie, T. and Tibshirani, R. (2010). Regularization paths for generalized linear models via coordinate descent. Journal of Statistical Software 33(1), 1-22. <https://doi.org/10.18637/jss.v033.i01> — Lasso coordinate descent.
- NIST Digital Library of Mathematical Functions. Release 1.2.9 of 2026-12-15. F. W. J. Olver, A. B. Olde Daalhuis, D. W. Lozier, B. I. Schneider, R. F. Boisvert, C. W. Clark, B. R. Miller, B. V. Saunders, H. S. Cohl, and M. A. McClain, eds. <https://dlmf.nist.gov/8.17> — Student-t p-values: equations 5.5.1, 5.11.14, 5.11.16, 5.11.18, 8.2.2, 8.4.6, 8.8.6, 8.17.1, 8.17.3, 8.17.20, 8.18.3 and 24.16.1; normal p-values: 7.2.2.
- Abramowitz, M. and Stegun, I. A., eds. (1964). Handbook of Mathematical Functions. National Bureau of Standards. Section 26.7, page 948 (tenth printing). <https://personal.math.ubc.ca/~cbm/aands/page_948.htm> — Student-t p-value as an incomplete beta function: equation 26.7.1.

Expected values in the tests: the p-values come from SciPy 1.18.0, called from Python 3.12.13 as `2 * scipy.stats.t.sf(abs(t), df)` and `2 * scipy.stats.norm.sf(abs(z))`. AIC and BIC of `fitWls` and the intervals of `predictOls` come from statsmodels 0.15.0. The others come from formulas the writing agent coded itself in plain Python, not the credited programs.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened. For the p-values in 0.1.2, the agent opened the DLMF and Abramowitz and Stegun pages above, and did not open the code they replace or SciPy's source; a few lines of mpmath's source appeared in an error message while checking answers. Still, AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/glm) holds the same list for programs.
