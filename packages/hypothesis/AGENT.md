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
- `mannWhitneyU`: uses exact subset-sum DP when `n1 + n2 <= 16` with no ties (as `scipy.stats.mannwhitneyu` does with `method="exact"`; not compared by running SciPy); otherwise uses tie-corrected normal approximation with `0.5` continuity correction.
- `wilcoxonSignedRank`: drops exact zero differences (`zero_method="wilcox"`), tie-corrected normal approximation with `0.5` continuity correction.
- `fisherExact2x2`: exact hypergeometric PMF via `logChoose`; two-sided p-value sums all outcomes with `P(x) <= P(a) * (1 + 1e-12)` (the usual two-sided rule of R `fisher.test` and `scipy.stats.fisher_exact`).
- `bootstrapMeanCi`: uses Type-7 quantiles from `sunholo/stats_desc/summary` at `alpha/2` and `1 - alpha/2`.
- Parametric tests (`oneSampleTTest`, `twoSampleTTest`, `welchTTest`, `pairedTTest`, `oneWayAnova`) shift and scale each group by its span (or maximum absolute value when the span overflows) so statistics stay invariant and finite across extreme scales (e.g. `1e200`, `1e-200`, subnormals) and large common offsets. Genuinely overflowing statistics (such as chi-squared on `1e200` counts, or a t/F statistic whose true value exceeds float64 range) return `Err`.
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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Cephes Math Library](https://www.netlib.org/cephes/) as kept in SciPy 1.18.1 (xsf) | ported from | kolmogorov.ail: limiting Kolmogorov distribution; changes are listed at the top of the file | Stephen L. Moshier; altered by Travis Oliphant | [BSD-3-Clause](https://github.com/scipy/xsf/blob/main/LICENSES_bundled.txt) |
| [SciPy](https://github.com/scipy/scipy) 1.18.1 | interface modelled on | Set of tests and the less/greater/two-sided choice | SciPy Developers; Enthought, Inc. | [BSD-3-Clause](https://github.com/scipy/scipy/blob/v1.18.1/LICENSE.txt) |
| [statsmodels](https://github.com/statsmodels/statsmodels) 0.15.0 | interface modelled on | Multiple-testing adjustment | statsmodels Developers | [BSD-3-Clause](https://github.com/statsmodels/statsmodels/blob/v0.15.0/LICENSE.txt) |
| [R](https://www.r-project.org/) 4.6.2 | interface modelled on | Test names and result fields | The R Core Team and contributors worldwide | [GPL-2.0-only OR GPL-3.0-only](https://www.r-project.org/Licenses/) |

Publications and standards:

- Welch, B. L. (1947). The generalization of 'Student's' problem when several different population variances are involved. Biometrika 34(1-2), 28-35. <https://doi.org/10.1093/biomet/34.1-2.28> — Welch t-test.
- Mann, H. B. and Whitney, D. R. (1947). On a test of whether one of two random variables is stochastically larger than the other. Annals of Mathematical Statistics 18(1), 50-60. <https://doi.org/10.1214/aoms/1177730491> — Mann-Whitney U.
- Wilcoxon, F. (1945). Individual comparisons by ranking methods. Biometrics Bulletin 1(6), 80-83. <https://doi.org/10.2307/3001968> — Signed-rank test.
- Benjamini, Y. and Hochberg, Y. (1995). Controlling the false discovery rate: a practical and powerful approach to multiple testing. Journal of the Royal Statistical Society Series B 57(1), 289-300. <https://doi.org/10.1111/j.2517-6161.1995.tb02031.x> — FDR adjustment.
- Stephens, M. A. (1970). Use of the Kolmogorov-Smirnov, Cramér-von Mises and related statistics without extensive tables. Journal of the Royal Statistical Society Series B 32(1), 115-122. <https://doi.org/10.1111/j.2517-6161.1970.tb00821.x> — Correction of the Kolmogorov-Smirnov statistic for finite samples; the paper itself was not opened.

Expected values in the tests: formulas the writing agent coded itself in plain Python, and SciPy 1.18.1 for `kolmogorov_test.ail`.

AI agents wrote this code. `kolmogorov.ail` was ported with the Cephes source open. For the rest, the saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/hypothesis) holds the same list for programs.

## Third-party notices

The package as a whole is under Apache-2.0; `kolmogorov.ail` contains code under the licences below.

### Cephes

```text
Name: Cephes
Files: include/xsf/cephes/*
License: BSD-3-Clause
  Distributed under 3-clause BSD license with permission from the author,
  see https://lists.debian.org/debian-legal/2004/12/msg00295.html

  Cephes Math Library Release 2.8:  June, 2000
  Copyright 1984, 1995, 2000 by Stephen L. Moshier

  This software is derived from the Cephes Math Library and is
  incorporated herein by permission of the author.

  All rights reserved.

  Redistribution and use in source and binary forms, with or without
  modification, are permitted provided that the following conditions are met:
      * Redistributions of source code must retain the above copyright
        notice, this list of conditions and the following disclaimer.
      * Redistributions in binary form must reproduce the above copyright
        notice, this list of conditions and the following disclaimer in the
        documentation and/or other materials provided with the distribution.
      * Neither the name of the <organization> nor the
        names of its contributors may be used to endorse or promote products
        derived from this software without specific prior written permission.

  THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
  ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
  WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
  DISCLAIMED. IN NO EVENT SHALL <COPYRIGHT HOLDER> BE LIABLE FOR ANY
  DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
  (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
  LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
  ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
  (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
  SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

### SciPy (xsf)

```text
BSD 3-Clause License

Copyright (c) 2024, SciPy

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its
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

### SciPy

```text
Copyright (c) 2001-2002 Enthought, Inc. 2003, SciPy Developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above
   copyright notice, this list of conditions and the following
   disclaimer in the documentation and/or other materials provided
   with the distribution.

3. Neither the name of the copyright holder nor the names of its
   contributors may be used to endorse or promote products derived
   from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```
