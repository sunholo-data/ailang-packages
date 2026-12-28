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
| `stdDev` | `(Array[float]) -> Option[float]` | `sqrt(variance)` |
| `sampleStdDev` | `(Array[float]) -> Option[float]` | `sqrt(sampleVariance)` |
| `skewness` | `(Array[float]) -> Option[float]` | Population Fisher-Pearson `m3 / m2^(3/2)` |
| `sampleSkewness` | `(Array[float]) -> Option[float]` | Adjusted `G1` (`N >= 3`, matches pandas / scipy `bias=False`) |
| `kurtosis` | `(Array[float]) -> Option[float]` | Population **excess** kurtosis `m4 / m2^2 - 3` (`Normal = 0`) |
| `quantile` | `(Array[float], float) -> Option[float]` | Type 7 linear interpolation (NumPy / R default / `std/numeric`) |
| `median` | `(Array[float]) -> Option[float]` | `quantile(xs, 0.5)` |
| `iqr` | `(Array[float]) -> Option[float]` | `Q3 - Q1` |
| `mad` | `(Array[float]) -> Option[float]` | Unscaled `median(|x - median(x)|)` (`scale=1.0`) |
| `histogramBins` | `(Array[float], int) -> Option[Array[HistBin]]` | Matches `numpy.histogram` (constant data expands to `[v - 0.5, v + 0.5]`) |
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

## Tolerances

- Frozen Python 3 (`statistics` / `math`) oracle tests verify agreement within `1e-12` (exact rational values match to `1e-15`).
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

## Credits & Inspiration

Descriptive statistics, correlation, ranking, and histogram APIs are inspired by **Python `statistics`**, **`scipy.stats`**, **NumPy**, and **R `stats`**, using **Hyndman & Fan (1996)** Type 7 quantile interpolation, adjusted **Fisher-Pearson** sample skewness, and tie-adjusted **Kendall tau-b (1945)**.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
