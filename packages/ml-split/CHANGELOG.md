# Changelog

## 0.2.0

- New: `groupTrainTestSplit`, `groupKFold`, `stratifiedGroupKFold` and `groupBootstrapSplits` keep rows that belong together, such as several rows about one patient, on the same side.
- The guide says when the other splits leak.
- Existing functions give the same results as before.
- Ships the licence text, and lists its sources in `ailang.toml`.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Uses `sunholo/prng` 0.1.1.
- No behaviour change.

## 0.1.0

Initial release of `sunholo/ml_split`:
- Pure deterministic dataset splitters (`sunholo/ml_split/split`) built on `sunholo/prng`: `Split`, `BootstrapSplit`, `trainTestSplit`, `kFoldSplit`, `stratifiedKFold`, `stratifiedKFoldInt`, `timeSeriesSplit`, `bootstrapSplits`.
- Property tests verifying train/test disjointness, complete index coverage, deterministic seed replay, zero temporal leakage, and exact class stratification balance.
- Pure `_smoke.ail`.
