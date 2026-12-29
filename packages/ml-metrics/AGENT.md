# sunholo/ml_metrics

Pure ML evaluation metrics over `Array[bool]` and `Array[float]`. Zero external package dependencies and zero effects (`[effects] max = []`).

## Modules

- `sunholo/ml_metrics/classification` — `ConfusionMatrix`, `cmTotal`, `confusionMatrix`, `confusionMatrixAt`, `accuracy`, `precision`, `recall`, `specificity`, `f1Score`, `fBetaScore`, `mcc`, `clampUnit`, `clampCorr`.
- `sunholo/ml_metrics/ranking` — Tie-aware trapezoidal `rocAuc`, `prAuc`, `eps`-clipped `logLoss`, `brierScore`.
- `sunholo/ml_metrics/regression` — `mse`, `rmse`, `mae`, `mape`, `r2`, `huberLoss`.
- `sunholo/ml_metrics/clustering` — `adjustedRandIndex(a, b)`: agreement of two groupings, given as group numbers. 1.0 is the same grouping, about 0.0 is chance.

## Conventions

- All metrics are total: mismatched lengths, empty arrays, invalid parameters (`beta < 0`, `eps <= 0` or `>= 0.5`, `delta <= 0`), zero denominators, or zero values in `mape`'s `yTrue` return `None`.
- **`None` where scikit-learn gives 0:** `precision`, `recall`, `f1Score`, `fBetaScore` and `mcc` return `None` when their denominator is zero, for example when a model puts everything in one class. scikit-learn returns 0.0 there. Decide what such a model should score before comparing models.
- `rocAuc` and `prAuc` group tied scores into single blocks (matching `scikit-learn`'s `roc_auc_score` and `auc(recall, precision)`).
- `rocAuc` and `prAuc` return `None` when a score is NaN. The other metrics pass NaN on: `Some(NaN)`.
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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [scikit-learn](https://github.com/scikit-learn/scikit-learn) 1.10.0 | data from | Small docstring example inputs used in tests and _smoke.ail | The scikit-learn developers | [BSD-3-Clause](https://github.com/scikit-learn/scikit-learn/blob/1.10.0/COPYING) |
| [scikit-learn](https://github.com/scikit-learn/scikit-learn) 1.10.0 | interface modelled on | Metric names, yTrue/yPred/yScore naming, population conventions | The scikit-learn developers | [BSD-3-Clause](https://github.com/scikit-learn/scikit-learn/blob/1.10.0/COPYING) |
| [scikit-learn](https://github.com/scikit-learn/scikit-learn) 1.10.0 | answers checked against | `adjustedRandIndex`, on six small examples | The scikit-learn developers | [BSD-3-Clause](https://github.com/scikit-learn/scikit-learn/blob/1.10.0/COPYING) |
| [yardstick (R)](https://cran.r-project.org/package=yardstick) 1.5.0 | general inspiration | Metric set in general | Max Kuhn, Davis Vaughan, Emil Hvitfeldt | [MIT](https://cran.r-project.org/package=yardstick) |

Publications and standards:

- Matthews, B. W. (1975). Comparison of the predicted and observed secondary structure of T4 phage lysozyme. Biochimica et Biophysica Acta, 405(2), 442-451. <https://doi.org/10.1016/0005-2795(75)90109-9> — Matthews correlation coefficient.
- Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. Monthly Weather Review, 78(1), 1-3. — Brier score.
- Huber, P. J. (1964). Robust estimation of a location parameter. Annals of Mathematical Statistics, 35(1), 73-101. <https://doi.org/10.1214/aoms/1177703732> — Huber loss.
- Hubert, L. and Arabie, P. (1985). Comparing partitions. Journal of Classification, 2(1), 193-218. <https://doi.org/10.1007/BF01908075> — Adjusted Rand index.

Expected values in the tests: formulas the writing agent coded itself in plain Python, not the credited programs. `adjustedRandIndex`: worked out by hand, and scikit-learn 1.10.0 run on 2026-12-29. A few small inputs are examples from the scikit-learn documentation.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/ml-metrics) holds the same list for programs.

## Third-party notices

### scikit-learn

Some small test inputs in `ml_metrics_test.ail` and `_smoke.ail` are examples from the scikit-learn documentation.

```text
BSD 3-Clause License

Copyright (c) 2007-2026 The scikit-learn developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
  and/or other materials provided with the distribution.

* Neither the name of the copyright holder nor the names of its
  contributors may be used to endorse or promote products derived from
  this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```
