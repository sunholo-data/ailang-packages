# Changelog

## 0.3.1

- Perf: eliminated per-coordinate `Array.set` copy inside `lassoCoordSweep` (accumulates updated coefficients in a list and builds the array once per sweep, $O(p)$ instead of $O(p^2)$ copies per sweep).

## 0.3.0

- New: `predictOls` predicts new rows, with confidence intervals of the mean and prediction intervals. Checked against statsmodels 0.15.0.
- Existing functions give the same results as before.
- Ships the licence text, and lists its sources in `ailang.toml`.

## 0.2.0

- **AIC and BIC of `fitWls` change.** They left out the term for the weights, `sum(log(w))`, so they were wrong unless all weights were 1. Comparing models that share the same weights gave the right order before too. They now agree with statsmodels 0.15.0 in 25 random fits, apart from the next point.
- `AGENT.md` says that AIC and BIC count the error variance as a parameter, which statsmodels does not, and what a weight of 0 does.

## 0.1.2

Version 0.1.1 was withdrawn for revision.

- `glm` computes its own p-values and no longer depends on `sunholo/special_math`. Same functions, types and error cases.
- Student-t p-values are written from the NIST Digital Library of Mathematical Functions and Abramowitz and Stegun, section 26.7. They agree with SciPy 1.18.0 to about 6e-13 relative in random tests from 2 to 10^7 degrees of freedom, and with the exact formula to 1e-15 at 1. Before, the difference grew to about 9e-9 at 10^6.
- Normal p-values (logistic and Poisson) use `erfc`, so small ones are no longer rounded to zero: before, everything beyond about |z| = 8.3 was reported as 0.
- New tests with SciPy reference values for both, down to 1e-300.
- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where the notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate.

## 0.1.1

- Much faster fits, from `sunholo/linalg` 0.1.1 and bulk array operations for `X^T X`, `X^T W X` and the linear predictor.
- `fitLasso` keeps the predictions up to date as each coefficient changes, so a sweep costs O(n p) instead of O(n p^2). They are recomputed from `X` at the start of every sweep.
- Same models, signatures and error cases. OLS, WLS and Lasso results can differ in the last digits.
- Requires AILANG >= 1.7.0, now declared in the manifest.

## 0.1.0

Initial release of `sunholo/glm`:
- Types and prediction helpers (`sunholo/glm/types`): `GlmError`, `GlmFamily`, `GlmSummary` (broom-style), `predictLinear`, `predictProb`, `predictCount`, numerically stable `sigmoid`, `isValidPenalty`, `isValidGlmTol`, `isPositiveMaxIter`.
- Pure estimators (`sunholo/glm/fit`): `fitOls` (QR + Student-t p-values), `fitWls` (weighted QR), `fitRidge` (L2-penalized normal equations + sandwich SEs), `fitLasso` (coordinate descent), `fitLogistic` (IRLS + Wald z p-values + McFadden pseudo-R^2), `fitPoisson` (IRLS + exact `lgamma` AIC/BIC + deviance pseudo-R^2).
- Frozen Python reference oracle tests (OLS, WLS, Ridge, Lasso, Logistic, Poisson) and OLS parameter recovery property tests.
