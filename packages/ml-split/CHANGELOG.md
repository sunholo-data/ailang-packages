# Changelog

## 0.1.0

Initial release of `sunholo/ml_split`:
- Pure deterministic dataset splitters (`sunholo/ml_split/split`) built on `sunholo/prng`: `Split`, `BootstrapSplit`, `trainTestSplit`, `kFoldSplit`, `stratifiedKFold`, `stratifiedKFoldInt`, `timeSeriesSplit`, `bootstrapSplits`.
- Property tests verifying train/test disjointness, complete index coverage, deterministic seed replay, zero temporal leakage, and exact class stratification balance.
- Pure `_smoke.ail`.
