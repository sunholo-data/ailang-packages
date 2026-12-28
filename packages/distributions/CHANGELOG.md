# Changelog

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
