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
| `kaplanMeier` | `(Array[SurvObs]) -> Option[KmResult]` | Greenwood SE + log-log 95% CI (`survfit` default) |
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

## Credits & Inspiration

API inspired by Python `lifelines` and R `survival`, implementing the Kaplan-Meier (1958) product-limit estimator, Greenwood (1926) variance formula, two-group log-rank test, and Cox (1972) proportional hazards with Breslow (1974) tie handling.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
