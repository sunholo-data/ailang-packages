# Changelog

## 0.1.0

Initial release of `sunholo/glm`:
- Types and prediction helpers (`sunholo/glm/types`): `GlmError`, `GlmFamily`, `GlmSummary` (broom-style), `predictLinear`, `predictProb`, `predictCount`, numerically stable `sigmoid`, `isValidPenalty`, `isValidGlmTol`, `isPositiveMaxIter`.
- Pure estimators (`sunholo/glm/fit`): `fitOls` (QR + Student-t p-values), `fitWls` (weighted QR), `fitRidge` (L2-penalized normal equations + sandwich SEs), `fitLasso` (coordinate descent), `fitLogistic` (IRLS + Wald z p-values + McFadden pseudo-R^2), `fitPoisson` (IRLS + exact `lgamma` AIC/BIC + deviance pseudo-R^2).
- Frozen Python reference oracle tests (OLS, WLS, Ridge, Lasso, Logistic, Poisson) and OLS parameter recovery property tests.
