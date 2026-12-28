# sunholo/ml_split

Pure deterministic ML dataset splitting built on `sunholo/prng` (`SplitMix64`). Zero effects (`[effects] max = []`).

## Dependencies

- `sunholo/prng` (local path dep `../prng` during co-development)

## Exports (`sunholo/ml_split/split`)

- `Split = { train: [int], test: [int] } deriving (Eq)`
- `BootstrapSplit = { inBag: [int], outOfBag: [int] } deriving (Eq)`
- `trainTestSplit(n, testRatio, seed) -> Option[Split]`
- `kFoldSplit(n, k, shuffleData, seed) -> Option[[Split]]`
- `stratifiedKFold(labels, k, seed) -> Option[[Split]]`
- `stratifiedKFoldInt(labels, k, seed) -> Option[[Split]]`
- `timeSeriesSplit(n, nSplits, minTrainSize) -> Option[[Split]]`
- `bootstrapSplits(n, nResamples, seed) -> Option[[BootstrapSplit]]`

## Validation

```bash
ailang lock
ailang check --package .
ailang check --strict-bytecode split.ail
ailang test --package .
HOME=/tmp ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --no-run --strict .
HOME=/tmp ailang pkg tree
```

## Credits & Inspiration

Deterministic train/test, k-fold, stratified k-fold, expanding-window time-series CV, and bootstrap splitters inspired by `scikit-learn` (`sklearn.model_selection`) and R `rsample`.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
