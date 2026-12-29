# sunholo/ml_preprocess

Pure ML feature preprocessing built on `sunholo/stats_desc`. Zero effects (`[effects] max = []`).

## Dependencies

- `sunholo/stats_desc` (local path dep `../stats-desc` during co-development)

## Modules

- `sunholo/ml_preprocess/scalers` — `StandardScaler`, `MinMaxScaler`, `RobustScaler` (`fit*`/`transform*`/`inverse*`), `ImputeStrategy`/`SimpleImputer`, `OneHotEncoder`, `dropFirstCategory`, `l2Normalize`.
- `sunholo/ml_preprocess/pca` — `PcaResult`, `pcaFitTransform(rows, nComponents, maxIter)` (centered sample covariance + deterministic power iteration with Hotelling deflation and sign canonicalization), `pcaTransform(fit, rows)`.

If the model has an intercept, use `dropFirstCategory(fitOneHot(values))`: with all categories the columns add up to the intercept, and least squares fails. `categories` then gives the column names, and the category left out is the baseline.

For held-out data, fit on the training rows only, then use `pcaTransform` on the test rows. If you scale first, scale the test rows with the scaler fitted on the training rows.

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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [scikit-learn](https://github.com/scikit-learn/scikit-learn) 1.10.0 | interface modelled on | StandardScaler, MinMaxScaler, RobustScaler, SimpleImputer, OneHotEncoder names and conventions | The scikit-learn developers | [BSD-3-Clause](https://github.com/scikit-learn/scikit-learn/blob/1.10.0/COPYING) |
| [recipes (R)](https://cran.r-project.org/package=recipes) 1.4.0 | general inspiration | Preprocessing steps in general | Max Kuhn, Hadley Wickham, Emil Hvitfeldt | [MIT](https://cran.r-project.org/package=recipes) |

Publications and standards:

- Hotelling, H. (1933). Analysis of a complex of statistical variables into principal components. Journal of Educational Psychology, 24, 417-441 and 498-520. <https://doi.org/10.1037/h0071325> — PCA and deflation.
- Smith, L. I. (2002). A tutorial on Principal Components Analysis. University of Otago, Computer Science Technical Report OUCS-2002-12. — Source of the PCA test points.

Expected values in the tests: formulas the writing agent coded itself in plain Python, not the credited programs. The PCA example uses the ten points believed to come from Lindsay Smith's tutorial.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/ml-preprocess) holds the same list for programs.
