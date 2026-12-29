# Changelog

## 0.1.2

- `quantile` for `Chi2`, `Gamma`, `Beta` and `FDist` is right to about 12 digits for small and extreme quantiles too. Before, it stopped at an absolute width of 1e-13: `quantile(Chi2(0.5), 0.001)` was off by more than 1%, quantiles below about 1e-14 were wrong altogether, and `FDist` quantiles stopped growing near 1e14.
- `quantile` for `StudentT` keeps its digits for `p` close to 0.5.
- `cdf` and `sf` of `FDist` and `Beta` keep their digits when the argument is very close to an end of the range. `cdf(FDist(...), infinity)` is 1, not NaN.

## 0.1.1

- Uses `sunholo/special_math` 0.2.0, whose incomplete gamma and beta functions are ports of the Cephes Math Library. Tail probabilities can differ in the last digits.
- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: the Python 3.14.5 `math` module and the writing agent's own decimal code; SciPy and R were not run.

## 0.1.0 (withdrawn)

Initial release of `sunholo/distributions`:
- Distribution ADTs and validators (`sunholo/distributions/types`): `ContinuousDist` (`Normal`, `StudentT`, `Chi2`, `FDist`, `Exponential`, `Gamma` with rate parameterization, `Beta`, `Uniform`, `LogNormal`) and `DiscreteDist` (`Binomial`, `Poisson`).
- Continuous distributions (`sunholo/distributions/continuous`): `mean`, `variance`, `logPdf`, `pdf`, `cdf`, `sf`, `quantile` (closed-form where available; adaptive bracketing + bisection otherwise).
- Discrete distributions (`sunholo/distributions/discrete`): `discreteMean`, `discreteVariance`, `logPmf`, `pmf`, `discreteCdf`, `discreteSf` (exact `incBeta`/`incGammaQ` identities), and `discreteQuantile` (binary search).
- Frozen Python 3.14.5 oracle tests across all 11 distributions plus monotonicity and quantile-CDF round-trip property tests.
