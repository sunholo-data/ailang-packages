# Changelog

## 0.1.0

Initial release of `sunholo/ml_preprocess`:
- Scalers, imputation, one-hot encoding, and L2 normalization (`sunholo/ml_preprocess/scalers`) built on `sunholo/stats_desc`: `StandardScaler`, `MinMaxScaler`, `RobustScaler`, `ImputeStrategy`, `SimpleImputer`, `OneHotEncoder`, `l2Normalize`.
- Principal Component Analysis (`sunholo/ml_preprocess/pca`): `PcaResult`, `pcaFitTransform` via centered sample covariance and deterministic power iteration with Hotelling deflation and sign canonicalization.
- Frozen Python 3 reference oracle tests, inverse-transform round-trip property tests, and pure `_smoke.ail`.
