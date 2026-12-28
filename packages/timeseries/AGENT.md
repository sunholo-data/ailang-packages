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

## Credits & Inspiration

API and semantics inspired by `pandas` (rolling windows, EWMA with `adjust=False`, fixed-bucket resampling, forward-fill `merge_asof`) and R `zoo`/`xts` time-series idioms, using compensated two-pass rolling standard deviation (`ddof=1`).

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
