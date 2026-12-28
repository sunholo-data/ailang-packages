# Changelog

## 0.2.1

- Uses `sunholo/prng` 0.1.1, `sunholo/stats_desc` 0.1.1.
- No behaviour change.

## 0.2.0

- The Kolmogorov distribution behind `ksTestTwoSample` is now a port of the Cephes Math Library as kept in SciPy 1.18.1 (BSD-3-Clause), in the new module `sunholo/hypothesis/kolmogorov`.
- Uses `sunholo/special_math` 0.2.0.
- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0 (withdrawn)

Initial release of `sunholo/hypothesis`:
- Shared types & distribution tail helpers (`types.ail`): `Alternative`, `HypTestResult`, `BootstrapCi`, `clampP`, `tCdf`, `tPValue`, `chi2Sf`, `fSf`.
- Parametric tests (`parametric.ail`): `oneSampleTTest`, `twoSampleTTest`, `welchTTest`, `pairedTTest`, `oneWayAnova`.
- Non-parametric & categorical tests (`nonparam.ail`): `mannWhitneyU` (exact DP for small no-tie samples, tie-corrected continuity-adjusted normal approx otherwise), `wilcoxonSignedRank`, `chiSquaredGoodnessOfFit`, `chiSquaredIndependence`, `fisherExact2x2`, `ksTestTwoSample`.
- Multiple testing & resampling (`adjust.ail`): `bonferroniAdjust`, `benjaminiHochbergFdr`, deterministic `bootstrapMeanCi` via `sunholo/prng`.
- Frozen Python reference oracle tests, p-value bound/symmetry property tests, and pure `_smoke.ail`.
