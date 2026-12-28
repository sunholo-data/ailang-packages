# sunholo/survival

Pure survival analysis built on `sunholo/special_math` and Core-1 `std/math`. Zero effects (`[effects] max = []`).

## Dependencies

- `sunholo/special_math` (local path dependency `../special-math` during Wave 2 development).

## Module: `sunholo/survival/survival`

| Symbol | Signature | Convention |
|--------|-----------|------------|
| `SurvObs` | `{ time: float, event: bool } deriving (Eq)` | `event = true` observed, `false` right-censored (`time >= 0`) |
| `KmPoint` | `{ time, nRisk, nEvent, nCensor, survival, stdErr, ciLower, ciUpper } deriving (Eq)` | Step curve row at each unique event time |
| `KmResult` | `{ curve: Array[KmPoint], medianSurvival: Option[float] } deriving (Eq)` | First time `survival <= 0.5` |
| `LogRankResult` | `{ chi2, pValue, df, observedA, expectedA, observedB, expectedB } deriving (Eq)` | `df == 1`, `pValue = incGammaQ(0.5, 0.5 * chi2)` |
| `CoxPhResult` | `{ beta, se, hazardRatio, zStat, pValue, converged, iterations } deriving (Eq)` | Breslow partial likelihood, two-sided Wald `pValue` |
| `clampUnit` | `(float) -> float` | Clamps to `[0.0, 1.0]` |
| `kaplanMeier` | `(Array[SurvObs]) -> Option[KmResult]` | Greenwood SE + log-log 95% CI (`conf.type="log-log"` in R `survfit`, whose default is `"log"`) |
| `kaplanMeierWith` | `(Array[SurvObs], bool) -> Option[KmResult]` | `true` = log-log CI, `false` = linear CI |
| `logRankTest` | `(Array[SurvObs], Array[SurvObs]) -> Option[LogRankResult]` | Two-group Mantel-Haenszel test with hypergeometric variance |
| `coxPh1d` | `(Array[SurvObs], Array[float]) -> Option[CoxPhResult]` | 1-covariate Cox PH with Breslow ties via Newton-Raphson |

## Effects & Limitations

- `[effects] max = []`: 100% pure (`! {}`).
- Requires AILANG `>=1.7.0` (Core-1 `std/math` via `sunholo/special_math`); `ailang.toml` stays `>=1.6.4` during local dev (`PUB027` expected until `v1.7.0`).
- Local path dep `../special-math` triggers `PUB015` during online smoke staging until Wave 2A is published; verify with `--no-run --strict` + direct `ailang run --entry main _smoke.ail`.

## Validation

```bash
ailang lock
ailang check --package .
ailang check --strict-bytecode survival.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --no-run --strict .
HOME=/tmp ailang pkg tree
ailang disasm survival.ail
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [lifelines](https://github.com/CamDavidsonPilon/lifelines) 0.30.3 | interface modelled on | Set of functions and the log-log interval default | Cameron Davidson-Pilon | [MIT](https://github.com/CamDavidsonPilon/lifelines/blob/v0.30.3/LICENSE) |
| [survival (R)](https://cran.r-project.org/package=survival) 3.8-13 | general inspiration | Scope of the survival functions | Terry M. Therneau, Thomas Lumley and others | [LGPL-2.0-or-later](https://cran.r-project.org/package=survival) |

Publications and standards:

- Kaplan, E. L. and Meier, P. (1958). Nonparametric estimation from incomplete observations. Journal of the American Statistical Association, 53(282), 457-481. <https://doi.org/10.1080/01621459.1958.10501452> — Survival curve.
- Mantel, N. (1966). Evaluation of survival data and two new rank order statistics arising in its consideration. Cancer Chemotherapy Reports, 50(3), 163-170. — Log-rank test.
- Cox, D. R. (1972). Regression models and life-tables. Journal of the Royal Statistical Society, Series B, 34(2), 187-220. <https://doi.org/10.1111/j.2517-6161.1972.tb00899.x> — Proportional hazards.
- Breslow, N. (1974). Covariance analysis of censored survival data. Biometrics, 30(1), 89-99. <https://doi.org/10.2307/2529620> — Tie handling.
- Greenwood, M. (1926). The natural duration of cancer. Reports on Public Health and Medical Subjects, 33, 1-26. HMSO. — Variance formula.

Expected values in the tests: formulas the writing agent coded itself in plain Python, not the credited programs. The data are made up.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/survival) holds the same list for programs.
