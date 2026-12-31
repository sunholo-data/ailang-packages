# Changelog

## Unreleased

- `stdDev`, `sampleStdDev`, `skewness`, `sampleSkewness`, `kurtosis` and the
  matching fields of `describe` no longer overflow or underflow on extreme data
  scales: moments are computed from deviations scaled by the largest absolute
  deviation (the approach `pearsonCorr` already used in 0.2.0). At
  `x = [1e200, 2e200, 4e200, 9e200]` they now give the NumPy/SciPy references
  (`3.082207001484488e200`, `3.5590260840104366e200`, `0.7684172579878226`,
  `-1.0`) instead of `inf` and `Some(NaN)`; at 1e-200 they give the same
  scale-free moment ratios and a non-zero `stdDev` instead of `0.0` and `None`.
  `variance`/`sampleVariance` are unchanged: the variance itself is not
  representable at those scales (`Some(inf)` at 1e200, `Some(0.0)` at 1e-200).
- `quantile` (and so `median`, `iqr`, `describe`) no longer interpolates when
  the quantile position is exactly on an element: `median([1.0, infinity, 3.0])`
  is now `3.0` instead of `NaN` (previously `0.0 * (inf - 3.0)` was `NaN`).
  Finite-data results are unchanged. Reference: NumPy 2.6.0, SciPy 1.18.1.
- No signature changes. Found by this repo's reference-checks
  (`reference-checks/RESULTS.md`).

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
