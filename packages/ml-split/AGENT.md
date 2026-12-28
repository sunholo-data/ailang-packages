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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [scikit-learn](https://github.com/scikit-learn/scikit-learn) 1.10.0 | interface modelled on | trainTestSplit, kFold, stratifiedKFold and timeSeriesSplit behaviour, including the fold-size rule | The scikit-learn developers | [BSD-3-Clause](https://github.com/scikit-learn/scikit-learn/blob/1.10.0/COPYING) |
| [rsample (R)](https://cran.r-project.org/package=rsample) 1.3.2 | general inspiration | In-bag and out-of-bag bootstrap splits | Hannah Frick, Fanny Chow, Max Kuhn and others | [MIT](https://cran.r-project.org/package=rsample) |

Publications and standards:

- Efron, B. (1979). Bootstrap methods: another look at the jackknife. Annals of Statistics, 7(1), 1-26. <https://doi.org/10.1214/aos/1176344552> — Bootstrap resampling.

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/ml-split) holds the same list for programs.
