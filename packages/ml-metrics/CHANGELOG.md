# Changelog

## 0.1.0

Initial release of `sunholo/ml_metrics`:
- Binary classification metrics (`sunholo/ml_metrics/classification`): `ConfusionMatrix`, `cmTotal`, `confusionMatrix`, `confusionMatrixAt`, `accuracy`, `precision`, `recall`, `specificity`, `f1Score`, `fBetaScore`, `mcc`, `clampUnit`, `clampCorr`.
- Ranking & probabilistic calibration metrics (`sunholo/ml_metrics/ranking`): tie-aware trapezoidal `rocAuc`, `prAuc`, `eps`-clipped `logLoss`, and `brierScore`.
- Regression metrics (`sunholo/ml_metrics/regression`): `mse`, `rmse`, `mae`, `mape` (fractional `[0, inf)`), `r2`, and `huberLoss`.
- Frozen Python 3 reference oracle tests, bounds/invariance property tests, and pure `_smoke.ail`.
