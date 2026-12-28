# Changelog

## 0.1.0

Initial release of `sunholo/survival`:
- Kaplan-Meier estimator (`kaplanMeier`, `kaplanMeierWith`): step survival curve, Greenwood standard errors, log-log (default) or linear 95% confidence intervals, and `medianSurvival`.
- Two-group Mantel-Haenszel log-rank test (`logRankTest`): exact hypergeometric variance, chi-squared statistic, observed/expected counts, and `pValue` via `sunholo/special_math/gamma.incGammaQ`.
- 1D Cox proportional hazards regression (`coxPh1d`): O(n) descending-time Breslow tie handling with mean-centered covariates and overflow-guarded Newton-Raphson returning `beta`, `se`, `hazardRatio`, `zStat`, `pValue`, `converged`, and `iterations`.
- Frozen Python 3.14.5 oracle tests and symmetry/invariance property tests.
