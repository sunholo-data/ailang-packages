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

## Credits & Inspiration

Feature scalers, imputers, one-hot encoding, L2 normalization, and PCA conventions inspired by `scikit-learn` (`sklearn.preprocessing`) and R `recipes`, using power iteration with Hotelling (1933) deflation for PCA.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
