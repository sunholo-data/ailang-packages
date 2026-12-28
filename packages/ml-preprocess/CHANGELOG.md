# Changelog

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
