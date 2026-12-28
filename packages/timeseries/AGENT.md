# sunholo/timeseries

Pure time-series primitives over `Array[float]` and `TimedPoint = { tsMs: int, value: float }`. Zero external package dependencies and zero effects (`[effects] max = []`).

## Modules

- `sunholo/timeseries/series` — Shift, differencing, rolling, expanding, EWMA, and autocorrelation operations over `Array[float]`.
- `sunholo/timeseries/timed` — Fixed-bucket resampling and timestamp joins over `Array[TimedPoint]`.

## Signatures & Conventions

### `sunholo/timeseries/series`

| Symbol | Signature | Convention |
|--------|-----------|------------|
| `clampNonNeg` | `(float) -> float` | Clamps tiny negative roundoff to `0.0` |
| `lag` | `(Array[float], int) -> Array[Option[float]]` | Right shift by `k >= 0` (`[]` if `k < 0`) |
| `lead` | `(Array[float], int) -> Array[Option[float]]` | Left shift by `k >= 0` (`[]` if `k < 0`) |
| `diff` | `(Array[float], int) -> Array[Option[float]]` | `xs[i] - xs[i - k]` (`[]` if `k < 0`) |
| `pctChange` | `(Array[float], int) -> Array[Option[float]]` | `(xs[i] - xs[i - k]) / xs[i - k]`; `None` on zero denom |
| `cumsum` | `(Array[float]) -> Array[float]` | Running cumulative sum |
| `expandingMean` | `(Array[float]) -> Array[float]` | Running arithmetic mean |
| `ewma` | `(Array[float], float) -> Option[Array[float]]` | `adjust=False` recursion for `0 < alpha <= 1` |
| `rollSum` | `(Array[float], int) -> Array[Option[float]]` | Trailing window sum (`[]` if `w <= 0`) |
| `rollMean` | `(Array[float], int) -> Array[Option[float]]` | Trailing window mean (`[]` if `w <= 0`) |
| `rollMin` | `(Array[float], int) -> Array[Option[float]]` | Trailing window minimum (`[]` if `w <= 0`) |
| `rollMax` | `(Array[float], int) -> Array[Option[float]]` | Trailing window maximum (`[]` if `w <= 0`) |
| `rollStd` | `(Array[float], int) -> Array[Option[float]]` | Sample std dev (`ddof=1`, compensated two-pass variance; `None` when `w == 1`) |
| `autocorr` | `(Array[float], int) -> Option[float]` | Full-series biased ACF estimator (`autocorr(xs, 0) == 1.0` for non-constant series) |

### `sunholo/timeseries/timed`

| Symbol | Signature | Convention |
|--------|-----------|------------|
| `TimedPoint` | `{ tsMs: int, value: float } deriving (Eq)` | Timestamped float observation |
| `AlignedPair` | `{ tsMs: int, left: float, right: float } deriving (Eq)` | Joined pair |
| `bucketStart` | `(int, int) -> int` | Euclidean floor-aligned bucket start (handles negative `tsMs`) |
| `isSortedByTs` | `(Array[TimedPoint]) -> bool` | Checks non-decreasing `tsMs` |
| `resampleMean` | `(Array[TimedPoint], int) -> Option[Array[TimedPoint]]` | Fixed bucket mean (sorts stably; `None` if `intervalMs <= 0`) |
| `resampleLast` | `(Array[TimedPoint], int) -> Option[Array[TimedPoint]]` | Last value per bucket by timestamp then input order |
| `alignInner` | `(Array[TimedPoint], Array[TimedPoint]) -> Array[AlignedPair]` | Exact timestamp inner join |
| `alignAsOf` | `(Array[TimedPoint], Array[TimedPoint]) -> Array[AlignedPair]` | Forward-fill as-of join (`r.tsMs <= l.tsMs`, drops leading unmatched left points) |

## Effects & Limitations

- `[effects] max = []`: 100% pure (`! {}`).
- `roll*` functions use direct window loops (exact, zero drift, compensated two-pass variance for `rollStd`); `O(n * w)` complexity.

## Validation

```bash
ailang check --package .
ailang check --strict-bytecode series.ail
ailang check --strict-bytecode timed.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
ailang disasm series.ail
ailang disasm timed.ail
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [pandas](https://github.com/pandas-dev/pandas) 3.1.2 | interface modelled on | pctChange, rolling windows, ewma with adjust=False, resample and backward merge_asof | The Pandas Development Team | [BSD-3-Clause](https://github.com/pandas-dev/pandas/blob/v3.1.2/LICENSE) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | answers checked against | rollStd values, through statistics.stdev | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Publications and standards:

- Chan, T. F., Golub, G. H. and LeVeque, R. J. (1983). Algorithms for Computing the Sample Variance: Analysis and Recommendations. The American Statistician 37(3), 242-247. <https://doi.org/10.1080/00031305.1983.10483115> — Corrected two-pass variance.

Expected values in the tests: Python 3.14.5 `statistics` for rolling values; otherwise formulas the writing agent coded itself in plain Python, not the credited programs.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/timeseries) holds the same list for programs.
