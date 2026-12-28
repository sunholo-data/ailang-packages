# sunholo/ml_metrics

Pure ML evaluation metrics over `Array[bool]` and `Array[float]`. Zero external package dependencies and zero effects (`[effects] max = []`).

## Modules

- `sunholo/ml_metrics/classification` — `ConfusionMatrix`, `cmTotal`, `confusionMatrix`, `confusionMatrixAt`, `accuracy`, `precision`, `recall`, `specificity`, `f1Score`, `fBetaScore`, `mcc`, `clampUnit`, `clampCorr`.
- `sunholo/ml_metrics/ranking` — Tie-aware trapezoidal `rocAuc`, `prAuc`, `eps`-clipped `logLoss`, `brierScore`.
- `sunholo/ml_metrics/regression` — `mse`, `rmse`, `mae`, `mape`, `r2`, `huberLoss`.

## Conventions

- All metrics are total: mismatched lengths, empty arrays, invalid parameters (`beta < 0`, `eps <= 0` or `>= 0.5`, `delta <= 0`), zero denominators, or zero values in `mape`'s `yTrue` return `None`.
- `rocAuc` and `prAuc` group tied scores into single blocks (matching `scikit-learn`'s `roc_auc_score` and `auc(recall, precision)`).
- `mape` returns the fractional error `mean(|(y - p) / y|)` in `[0, inf)` (multiply by `100.0` for percent).
- `mcc` uses float products internally to avoid `int64` overflow on large counts.
- All numeric loops are tail-recursive over `Array` with `std/array.get`/`length` for bytecode VM and WASM kernel compatibility.

## Validation

```bash
ailang check --package .
ailang check --strict-bytecode classification.ail
ailang check --strict-bytecode ranking.ail
ailang check --strict-bytecode regression.ail
ailang test --package .
ailang pkg quality --strict .
ailang disasm regression.ail
```
