# Changelog

## 0.1.0

Initial release of `sunholo/distributions`:
- Distribution ADTs and validators (`sunholo/distributions/types`): `ContinuousDist` (`Normal`, `StudentT`, `Chi2`, `FDist`, `Exponential`, `Gamma` with rate parameterization, `Beta`, `Uniform`, `LogNormal`) and `DiscreteDist` (`Binomial`, `Poisson`).
- Continuous distributions (`sunholo/distributions/continuous`): `mean`, `variance`, `logPdf`, `pdf`, `cdf`, `sf`, `quantile` (closed-form where available; adaptive bracketing + bisection otherwise).
- Discrete distributions (`sunholo/distributions/discrete`): `discreteMean`, `discreteVariance`, `logPmf`, `pmf`, `discreteCdf`, `discreteSf` (exact `incBeta`/`incGammaQ` identities), and `discreteQuantile` (binary search).
- Frozen Python 3.14.5 oracle tests across all 11 distributions plus monotonicity and quantile-CDF round-trip property tests.
