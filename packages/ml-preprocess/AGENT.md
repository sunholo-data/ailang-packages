# sunholo/ml_preprocess

Pure ML feature preprocessing built on `sunholo/stats_desc`. Zero effects (`[effects] max = []`).

## Dependencies

- `sunholo/stats_desc` (local path dep `../stats-desc` during co-development)

## Modules

- `sunholo/ml_preprocess/scalers` — `StandardScaler`, `MinMaxScaler`, `RobustScaler` (`fit*`/`transform*`/`inverse*`), `ImputeStrategy`/`SimpleImputer`, `OneHotEncoder`, `l2Normalize`.
- `sunholo/ml_preprocess/pca` — `PcaResult`, `pcaFitTransform(rows, nComponents, maxIter)` (centered sample covariance + deterministic power iteration with Hotelling deflation and sign canonicalization).

## Validation

```bash
ailang lock
ailang check --package .
ailang check --strict-bytecode scalers.ail
ailang check --strict-bytecode pca.ail
ailang test --package .
HOME=/tmp ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --no-run --strict .
HOME=/tmp ailang pkg tree
ailang disasm pca.ail
```
