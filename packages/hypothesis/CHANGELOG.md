# Changelog

## 0.1.0

Initial release of `sunholo/hypothesis`:
- Shared types & distribution tail helpers (`types.ail`): `Alternative`, `HypTestResult`, `BootstrapCi`, `clampP`, `tCdf`, `tPValue`, `chi2Sf`, `fSf`.
- Parametric tests (`parametric.ail`): `oneSampleTTest`, `twoSampleTTest`, `welchTTest`, `pairedTTest`, `oneWayAnova`.
- Non-parametric & categorical tests (`nonparam.ail`): `mannWhitneyU` (exact DP for small no-tie samples, tie-corrected continuity-adjusted normal approx otherwise), `wilcoxonSignedRank`, `chiSquaredGoodnessOfFit`, `chiSquaredIndependence`, `fisherExact2x2`, `ksTestTwoSample`.
- Multiple testing & resampling (`adjust.ail`): `bonferroniAdjust`, `benjaminiHochbergFdr`, deterministic `bootstrapMeanCi` via `sunholo/prng`.
- Frozen Python reference oracle tests, p-value bound/symmetry property tests, and pure `_smoke.ail`.
