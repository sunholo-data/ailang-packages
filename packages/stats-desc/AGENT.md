# sunholo/stats_desc

Pure descriptive statistics over `Array[float]` (with `[float]` convenience wrappers). Zero external package dependencies and zero effects (`[effects] max = []`).

## Modules

- `sunholo/stats_desc/summary` — Univariate moments, quantiles, IQR, MAD, histograms, and `describe`.
- `sunholo/stats_desc/corr` — Covariance, Pearson, Spearman, Kendall tau-b, and average-tie ranking.
- `sunholo/stats_desc/lists` — `[float]` wrappers delegating to `summary` and `corr`.

## Import Paths & Signatures

### `sunholo/stats_desc/summary`

```ailang
import pkg/sunholo/stats_desc/summary (
  HistBin, Summary,
  nonNegVar, clampBinIndex,
  mean, weightedMean, variance, sampleVariance, stdDev, sampleStdDev,
  skewness, sampleSkewness, kurtosis,
  quantile, median, iqr, mad, histogramBins, describe
)
```

| Symbol | Signature | Formula / Convention |
|--------|-----------|----------------------|
| `HistBin` | `{ lo: float, hi: float, count: int } deriving (Eq)` | Equal-width bin `[lo, hi)` (last bin closed) |
| `Summary` | `{ count: int, mean: float, variance: float, stdDev: float, sampleVariance: Option[float], sampleStdDev: Option[float], min: float, q25: float, median: float, q75: float, max: float, iqr: float, skewness: Option[float], kurtosis: Option[float] } deriving (Eq)` | Never emits silent NaN for `N == 1` or constant data |
| `mean` | `(Array[float]) -> Option[float]` | Arithmetic mean (`None` if empty) |
| `weightedMean` | `(Array[float], Array[float]) -> Option[float]` | Non-negative weights summing > 0 |
| `variance` | `(Array[float]) -> Option[float]` | Population (`N`), compensated two-pass |
| `sampleVariance` | `(Array[float]) -> Option[float]` | Unbiased Bessel (`N - 1`, `None` if `N < 2`) |
| `stdDev` | `(Array[float]) -> Option[float]` | Computed from deviations scaled by the largest one (see *Extreme scales*); equals `sqrt(variance)` whenever the variance is representable |
| `sampleStdDev` | `(Array[float]) -> Option[float]` | Computed as `stdDev` is, with the `N - 1` divisor |
| `skewness` | `(Array[float]) -> Option[float]` | Population Fisher-Pearson `m3 / m2^(3/2)`, from scaled deviations (see *Extreme scales*) |
| `sampleSkewness` | `(Array[float]) -> Option[float]` | Adjusted `G1` (`N >= 3`, same definition as SciPy `bias=False`) |
| `kurtosis` | `(Array[float]) -> Option[float]` | Population **excess** kurtosis `m4 / m2^2 - 3` (`Normal = 0`), from scaled deviations (see *Extreme scales*) |
| `quantile` | `(Array[float], float) -> Option[float]` | Type 7 linear interpolation (NumPy / R default / `std/numeric`); no interpolation when the position is exactly on an element |
| `median` | `(Array[float]) -> Option[float]` | `quantile(xs, 0.5)` |
| `iqr` | `(Array[float]) -> Option[float]` | `Q3 - Q1` |
| `mad` | `(Array[float]) -> Option[float]` | Unscaled `median(|x - median(x)|)` (`scale=1.0`) |
| `histogramBins` | `(Array[float], int) -> Option[Array[HistBin]]` | Follows the `numpy.histogram` edge rules, without its correction for rounding at bin edges (constant data expands to `[v - 0.5, v + 0.5]`) |
| `describe` | `(Array[float]) -> Option[Summary]` | Full univariate summary |

### `sunholo/stats_desc/corr`

```ailang
import pkg/sunholo/stats_desc/corr (
  clampCorr, covariance, popCovariance, pearsonCorr,
  ranks, spearmanCorr, kendallTau
)
```

| Symbol | Signature | Convention |
|--------|-----------|------------|
| `clampCorr` | `(float) -> float` | Clamps to `[-1.0, 1.0]` |
| `covariance` | `(Array[float], Array[float]) -> Option[float]` | Sample covariance (`N - 1`) |
| `popCovariance` | `(Array[float], Array[float]) -> Option[float]` | Population covariance (`N`) |
| `pearsonCorr` | `(Array[float], Array[float]) -> Option[float]` | Pearson `r` in `[-1.0, 1.0]` |
| `ranks` | `(Array[float]) -> Array[float]` | 1-based fractional average ties |
| `spearmanCorr` | `(Array[float], Array[float]) -> Option[float]` | `pearsonCorr(ranks(x), ranks(y))` |
| `kendallTau` | `(Array[float], Array[float]) -> Option[float]` | Kendall tau-b (tie-adjusted) |

### `sunholo/stats_desc/lists`

Wrappers suffixed with `List`: `meanList`, `weightedMeanList`, `varianceList`, `sampleVarianceList`, `stdDevList`, `sampleStdDevList`, `skewnessList`, `sampleSkewnessList`, `kurtosisList`, `quantileList`, `medianList`, `iqrList`, `madList`, `covarianceList`, `popCovarianceList`, `pearsonCorrList`, `spearmanCorrList`, `kendallTauList`, `ranksList`, `histogramBinsList`, `describeList`.

## Extreme scales

`stdDev`, `sampleStdDev`, `skewness`, `sampleSkewness` and `kurtosis` compute
their moments from deviations scaled by the largest absolute deviation (the
same trick `pearsonCorr` uses), so squaring neither overflows nor underflows.
For `x = [1e200, 2e200, 4e200, 9e200]` they give the NumPy 2.6.0 / SciPy 1.18.1
references (`stdDev` 3.082207001484488e200, `sampleStdDev`
3.5590260840104366e200, `skewness` 0.7684172579878226, `kurtosis` -1.0), and
the same holds at 1e-200 instead of 1e200. `variance` and `sampleVariance`
return the float closest to the true value: `Some(inf)` at a scale of 1e200,
where the variance does not fit in a float, and `Some(0.0)` at 1e-200, where it
underflows. `quantile` (and so `median`, `iqr`, `describe`) returns an element
directly when the quantile position lands exactly on it, so `median([1.0,
infinity, 3.0])` is `3.0`, not `NaN`.

## NaN

- `ranks` gives NaN for every element if any value is NaN, as SciPy's `rankdata` does.
- `pearsonCorr`, `spearmanCorr` and `kendallTau` give `None`.
- The other functions pass NaN on, as `Some(NaN)`.

## Tolerances

- Tests agree within `1e-12` (`1e-15` for exact rational values) with Python 3 values: `statistics` for variance, standard deviation and covariance, and separately written Python formulas for the rest.
- Compensated two-pass variance is tested on large-offset data `[1e9 + 1 .. 1e9 + 5]` to within `1e-12` of exact `2.0` (population) and `2.5` (sample).

## Validation

```bash
ailang check --package .
ailang check --strict-bytecode summary.ail
ailang check --strict-bytecode corr.ail
ailang check --strict-bytecode lists.ail
ailang test --package .
ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [SciPy](https://github.com/scipy/scipy) 1.18.1 | interface modelled on | Function set and conventions such as excess kurtosis, Type 7 quantiles and histogram edges | SciPy Developers; Enthought, Inc. | [BSD-3-Clause](https://github.com/scipy/scipy/blob/v1.18.1/LICENSE.txt) |
| [NumPy](https://github.com/numpy/numpy) 2.5.5 | interface modelled on | Function set and conventions such as excess kurtosis, Type 7 quantiles and histogram edges | NumPy Developers | [BSD-3-Clause](https://github.com/numpy/numpy/blob/v2.5.5/LICENSE.txt) |
| [R](https://www.r-project.org/) 4.6.2 | interface modelled on | Function set and conventions such as excess kurtosis, Type 7 quantiles and histogram edges | The R Core Team and contributors worldwide | [GPL-2.0-only OR GPL-3.0-only](https://www.r-project.org/Licenses/) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | answers checked against | variance, standard deviation and covariance values | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Publications and standards:

- Hyndman, R. J. and Fan, Y. (1996). Sample quantiles in statistical packages. The American Statistician, 50(4), 361-365. <https://doi.org/10.1080/00031305.1996.10473566> — Type 7 quantile definition.
- Chan, T. F., Golub, G. H. and LeVeque, R. J. (1983). Algorithms for computing the sample variance: analysis and recommendations. The American Statistician, 37(3), 242-247. <https://doi.org/10.1080/00031305.1983.10483115> — Corrected two-pass variance.
- Kendall, M. G. (1945). The treatment of ties in ranking problems. Biometrika, 33(3), 239-251. <https://doi.org/10.1093/biomet/33.3.239> — Tau-b.
- Joanes, D. N. and Gill, C. A. (1998). Comparing measures of sample skewness and kurtosis. The Statistician, 47(1), 183-189. <https://doi.org/10.1111/1467-9884.00122> — Adjusted sample skewness.

Expected values in the tests: Python 3.14.5 `statistics` for variance, standard deviation and covariance; otherwise formulas the writing agent coded itself in plain Python, not the credited programs.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/stats-desc) holds the same list for programs.
