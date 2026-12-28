# Changelog

## 0.1.0

Initial release of `sunholo/stats_desc`:
- Univariate statistics (`sunholo/stats_desc/summary`): `mean`, `weightedMean`, compensated two-pass `variance`/`sampleVariance`/`stdDev`/`sampleStdDev`, `skewness`/`sampleSkewness`, excess `kurtosis`, Type 7 `quantile`/`median`, `iqr`, unscaled `mad`, equal-width `histogramBins`, and `describe`.
- Bivariate statistics and ranking (`sunholo/stats_desc/corr`): `covariance`, `popCovariance`, `pearsonCorr`, `ranks` (1-based average ties), `spearmanCorr`, and `kendallTau` (tau-b with tie correction).
- `[float]` convenience wrappers (`sunholo/stats_desc/lists`).
- Frozen Python 3 (`statistics`/`math`) oracle test cases with documented IEEE-754 tolerances and algebraic properties.
