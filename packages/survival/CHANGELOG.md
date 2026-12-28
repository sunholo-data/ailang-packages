# Changelog

## 0.1.1

- Uses `sunholo/special_math` 0.2.0, whose incomplete gamma and beta functions are ports of the Cephes Math Library. Tail probabilities can differ in the last digits.
- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs. The data are made up.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0 (withdrawn)

Initial release of `sunholo/survival`:
- Kaplan-Meier estimator (`kaplanMeier`, `kaplanMeierWith`): step survival curve, Greenwood standard errors, log-log (default) or linear 95% confidence intervals, and `medianSurvival`.
- Two-group Mantel-Haenszel log-rank test (`logRankTest`): exact hypergeometric variance, chi-squared statistic, observed/expected counts, and `pValue` via `sunholo/special_math/gamma.incGammaQ`.
- 1D Cox proportional hazards regression (`coxPh1d`): O(n) descending-time Breslow tie handling with mean-centered covariates and overflow-guarded Newton-Raphson returning `beta`, `se`, `hazardRatio`, `zStat`, `pValue`, `converged`, and `iterations`.
- Frozen Python 3.14.5 oracle tests and symmetry/invariance property tests.
