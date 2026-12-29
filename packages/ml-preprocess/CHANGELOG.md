# Changelog

## 0.3.1

- Raises the AILANG floor from `>=1.6.4` to `>=1.7.0`: the package depends on `sunholo/stats_desc` 0.2.0, which itself requires AILANG `>=1.7.0`, so 0.3.0 never worked on 1.6.x despite declaring it. No behaviour change.

## 0.3.0

- New: `dropFirstCategory` removes the first category of a one-hot encoder, for models with an intercept.
- Existing functions give the same results as before.

## 0.2.0

- New: `pcaTransform` projects new rows, such as test rows, onto fitted components.
- Existing functions give the same results as before.
- Ships the licence text, and lists its sources in `ailang.toml`.

## 0.1.2

- `l2Normalize` is right for very large and very small vectors. `[3e200, 4e200]` gave zeros and `[3e-200, 4e-200]` was returned unchanged.
- `pcaFitTransform` iterates until the component itself stops moving. It stopped early, with errors up to 4e-6. A larger `maxIter` is now used if it is needed.
- `pcaFitTransform` works for data on a small scale. Below about 1e-8 it returned its starting vector.
- Uses `stats_desc` 0.2.0, so both can be installed together.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs. The PCA example uses the ten points believed to come from Lindsay Smith's tutorial.
- Uses `sunholo/stats_desc` 0.1.1.
- No behaviour change.

## 0.1.0

Initial release of `sunholo/ml_preprocess`:
- Scalers, imputation, one-hot encoding, and L2 normalization (`sunholo/ml_preprocess/scalers`) built on `sunholo/stats_desc`: `StandardScaler`, `MinMaxScaler`, `RobustScaler`, `ImputeStrategy`, `SimpleImputer`, `OneHotEncoder`, `l2Normalize`.
- Principal Component Analysis (`sunholo/ml_preprocess/pca`): `PcaResult`, `pcaFitTransform` via centered sample covariance and deterministic power iteration with Hotelling deflation and sign canonicalization.
- Frozen Python 3 reference oracle tests, inverse-transform round-trip property tests, and pure `_smoke.ail`.
