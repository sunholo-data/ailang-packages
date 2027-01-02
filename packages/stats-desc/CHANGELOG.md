# Changelog

## 0.2.1

- Fix: scaled central moments by `maxAbsDev` so `stdDev`, `sampleStdDev`, `skewness`, `sampleSkewness`, `kurtosis`, and `describe` no longer overflow at `1e200` or underflow at `1e-200`.
- Fix: `quantileSorted` short-circuits `frac == 0.0` and `vlo == vhi` so `median([1.0, Inf, 3.0])` returns `Some(3.0)` instead of `NaN`; `quantile`/`median`/`iqr` propagate `NaN` cleanly instead of sorting `NaN` arbitrarily.
- Fix: `histogramBins` compares sorted values directly against each bin's `binHi` edge instead of dividing by `width`, eliminating float-division bin-edge drift against `numpy.histogram`.

## 0.2.0

- `ranks`, `spearmanCorr` and `kendallTau` gave ordinary-looking numbers when the data held NaN. Now `ranks` gives NaN for every element, and the correlations give `None`. **`pearsonCorr` also gives `None` instead of `Some(NaN)`.**
- `pearsonCorr` works for very large and very small data: at a scale of 1e200 it gave -0.0 instead of -0.79.
- No signature changes. Requires ailang 1.7.0.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: Python 3.14.5 `statistics` for variance, standard deviation and covariance; otherwise formulas the writing agent coded itself in plain Python, not the credited programs.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

Initial release of `sunholo/stats_desc`:
- Univariate statistics (`sunholo/stats_desc/summary`): `mean`, `weightedMean`, compensated two-pass `variance`/`sampleVariance`/`stdDev`/`sampleStdDev`, `skewness`/`sampleSkewness`, excess `kurtosis`, Type 7 `quantile`/`median`, `iqr`, unscaled `mad`, equal-width `histogramBins`, and `describe`.
- Bivariate statistics and ranking (`sunholo/stats_desc/corr`): `covariance`, `popCovariance`, `pearsonCorr`, `ranks` (1-based average ties), `spearmanCorr`, and `kendallTau` (tau-b with tie correction).
- `[float]` convenience wrappers (`sunholo/stats_desc/lists`).
- Frozen Python 3 (`statistics`/`math`) oracle test cases with documented IEEE-754 tolerances and algebraic properties.
