# sunholo/hypothesis

## When to use this package
Pure statistical hypothesis testing (`[effects] max = []`) built on `sunholo/special_math`, `sunholo/stats_desc`, and `sunholo/prng` plus Core-1 `std/math`.

> **Toolchain note:** Requires AILANG `>=1.7.0` (Core-1 `std/math.{isFinite, isInf}` via direct use and `sunholo/special_math`). `ailang.toml` stays `>=1.6.4` during local dev against `v1.6.4-72` (`PUB027` expected until the `v1.7.0` stdlib ledger tag).

## Modules
- `sunholo/hypothesis/types` — `Alternative` (`TwoSided | Less | Greater`), `HypTestResult` (`{ statistic, pValue, df, method }`), `BootstrapCi` (`{ estimate, lower, upper, alpha, nBoot }`), `clampP`, `tCdf`, `tPValue`, `chi2Sf`, `fSf`.
- `sunholo/hypothesis/parametric` — `oneSampleTTest`, `twoSampleTTest` (pooled Student), `welchTTest` (Welch-Satterthwaite), `pairedTTest`, `oneWayAnova` (`df` stores `df1 = k - 1`; `df2 = N - k` recorded in `method`).
- `sunholo/hypothesis/nonparam` — `mannWhitneyU`, `wilcoxonSignedRank`, `chiSquaredGoodnessOfFit`, `chiSquaredIndependence` (Pearson, no Yates correction), `fisherExact2x2`, `ksTestTwoSample` (Stephens asymptotic Kolmogorov distribution).
- `sunholo/hypothesis/adjust` — `bonferroniAdjust`, `benjaminiHochbergFdr`, `bootstrapMeanCi` (deterministic percentile CI via explicit `prng` seed).

## Conventions
- `mannWhitneyU`: uses exact subset-sum DP when `n1 + n2 <= 16` with no ties (matches `scipy.stats.mannwhitneyu(..., method="exact")`); otherwise uses tie-corrected normal approximation with `0.5` continuity correction.
- `wilcoxonSignedRank`: drops exact zero differences (`zero_method="wilcox"`), tie-corrected normal approximation with `0.5` continuity correction.
- `fisherExact2x2`: exact hypergeometric PMF via `logChoose`; two-sided p-value sums all outcomes with `P(x) <= P(a) * (1 + 1e-12)` (matches R `fisher.test` / `scipy.stats.fisher_exact`).
- `bootstrapMeanCi`: uses Type-7 quantiles from `sunholo/stats_desc/summary` at `alpha/2` and `1 - alpha/2`.
- All exported functions return `Result[..., string]` on invalid inputs (too few observations, non-finite values, zero variance, negative counts, out-of-range p-values) instead of silent `NaN`.

## Validation
```bash
ailang lock
ailang check --package .
ailang check --strict-bytecode types.ail
ailang check --strict-bytecode parametric.ail
ailang check --strict-bytecode nonparam.ail
ailang check --strict-bytecode adjust.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --no-run --strict .
HOME=/tmp ailang pkg tree
ailang disasm parametric.ail
ailang disasm nonparam.ail
ailang disasm adjust.ail
```

## Credits & Inspiration

Test interfaces inspired by `scipy.stats`, `statsmodels.stats.multitest`, and R `stats` (`htest`), implementing Student/Welch (1947) t-tests, one-way ANOVA, Mann-Whitney U (1947), Wilcoxon signed-rank (1945), chi-squared, Fisher's exact test, Kolmogorov-Smirnov, Bonferroni and Benjamini-Hochberg (1995) FDR corrections, and deterministic bootstrap CIs.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
