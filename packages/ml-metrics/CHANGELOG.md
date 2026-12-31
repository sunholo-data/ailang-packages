# Changelog

## 0.2.0

- New: `adjustedRandIndex` in `sunholo/ml_metrics/clustering` compares two groupings.
- The guide says where `None` is returned and scikit-learn gives 0.
- Existing functions give the same results as before.
- Ships the licence text, and lists its sources in `ailang.toml`.

## 0.1.2

- `rocAuc` and `prAuc` never returned when a score was NaN: they used a full processor core until stopped. They now return `None`. **If scores can come from outside your program, upgrade.**
- `AGENT.md` says what the metrics do with NaN.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on, with third-party notices.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs. A few small inputs are examples from the scikit-learn documentation.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

Initial release of `sunholo/ml_metrics`:
- Binary classification metrics (`sunholo/ml_metrics/classification`): `ConfusionMatrix`, `cmTotal`, `confusionMatrix`, `confusionMatrixAt`, `accuracy`, `precision`, `recall`, `specificity`, `f1Score`, `fBetaScore`, `mcc`, `clampUnit`, `clampCorr`.
- Ranking & probabilistic calibration metrics (`sunholo/ml_metrics/ranking`): tie-aware trapezoidal `rocAuc`, `prAuc`, `eps`-clipped `logLoss`, and `brierScore`.
- Regression metrics (`sunholo/ml_metrics/regression`): `mse`, `rmse`, `mae`, `mape` (fractional `[0, inf)`), `r2`, and `huberLoss`.
- Frozen Python 3 reference oracle tests, bounds/invariance property tests, and pure `_smoke.ail`.
