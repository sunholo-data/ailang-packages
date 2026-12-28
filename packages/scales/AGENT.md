# sunholo/scales — Agent Guide

Layer 1 pure visualization scales and nice axis tick generation (`[effects] max = []`, zero external package dependencies).

## Import Paths

```ailang
import pkg/sunholo/scales/scale (LinearScale, LogScale, BandScale, ThresholdScale, linearScale, applyLinear, invertLinear, clampLinear, logScale, applyLog, invertLog, bandScale, bandStep, bandwidth, applyBand, thresholdScale, thresholdIndex, applyThreshold)
import pkg/sunholo/scales/ticks (niceNum, niceDomain, niceStep, niceTicks, logTicks)
```

## Module Signatures

### `sunholo/scales/scale`

- `type LinearScale = { dMin: float, dMax: float, rMin: float, rMax: float }`
- `type LogScale = { dMin: float, dMax: float, rMin: float, rMax: float, base: float }`
- `type BandScale = { domain: [string], rMin: float, rMax: float, paddingInner: float, paddingOuter: float }`
- `type ThresholdScale[a] = { thresholds: [float], values: [a] }`
- `linearScale(dMin: float, dMax: float, rMin: float, rMax: float) -> Result[LinearScale, string]` — rejects NaN or degenerate (`dMin == dMax`) domains.
- `applyLinear(s: LinearScale, x: float) -> float` — affine mapping from domain to range (unclamped).
- `invertLinear(s: LinearScale, y: float) -> Result[float, string]` — rejects degenerate (`rMin == rMax`) ranges.
- `clampLinear(s: LinearScale, x: float) -> float` — clamps `x` to `[min(dMin, dMax), max(dMin, dMax)]` before applying (supports reversed domains).
- `logScale(dMin: float, dMax: float, rMin: float, rMax: float, base: float) -> Result[LogScale, string]` — requires `dMin > 0`, `dMax > 0`, `dMin != dMax`, `base > 1`.
- `applyLog(s: LogScale, x: float) -> Result[float, string]` — rejects `x <= 0` or NaN.
- `invertLog(s: LogScale, y: float) -> Result[float, string]` — rejects degenerate (`rMin == rMax`) ranges.
- `bandScale(domain: [string], rMin: float, rMax: float, paddingInner: float, paddingOuter: float) -> Result[BandScale, string]` — requires `paddingInner` in `[0.0, 1.0)` and `paddingOuter >= 0.0`.
- `bandStep(s: BandScale) -> float` / `bandwidth(s: BandScale) -> float` — band spacing formulas from D3, for default alignment; reversed ranges give negative widths.
- `applyBand(s: BandScale, category: string) -> Option[float]` — band start position (`None` if category is absent).
- `thresholdScale[a](thresholds: [float], values: [a]) -> Result[ThresholdScale[a], string]` — requires `length(values) == length(thresholds) + 1` and strictly ascending `thresholds`.
- `thresholdIndex(thresholds: [float], x: float) -> int` — count of thresholds `<= x` in `[0, length(thresholds)]`.
- `applyThreshold[a](s: ThresholdScale[a], x: float) -> Option[a]` — selects bin value for `x`.

### `sunholo/scales/ticks`

- `niceNum(range: float, round: bool) -> float` — Heckbert (1990) nice number rounding to `{1, 2, 5, 10} * 10^k`.
- `niceStep(minVal: float, maxVal: float, targetTicks: int) -> float` — nice tick spacing (clamps `targetTicks >= 2`, handles reversed/degenerate domains).
- `niceDomain(minVal: float, maxVal: float, targetTicks: int) -> (float, float)` — expanded nice `(lo, hi)` bounds covering `[min(minVal, maxVal), max(minVal, maxVal)]`.
- `niceTicks(minVal: float, maxVal: float, targetTicks: int) -> [float]` — sorted tick positions `k * step` (integer-indexed to avoid cumulative rounding drift; snaps `-0.0` to `0.0`).
- `logTicks(minVal: float, maxVal: float, base: float) -> [float]` — integer powers `base^k` inside `[minVal, maxVal]` (`[]` if invalid inputs or no integer power inside; capped at 1024 ticks).

## Conventions & Oracles

- Reference oracle vectors in `scales_test.ail` were computed offline with separately written Python 3 versions of the Heckbert (1990) and D3 `scaleBand` formulas.
- `logTicks` uses a `1e-12` tolerance on `ceil(log_b(min) - eps)` / `floor(log_b(max) + eps)` so exact powers like `log10(1000.0)` are never dropped by binary float rounding.

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode scale.ail ticks.ail
ailang test --package .
ailang pkg quality --strict .
ailang disasm scale.ail
ailang disasm ticks.ail
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Graphics Gems](https://github.com/erich666/GraphicsGems) | ported from | niceNum (nice.ail), tick step and nice domain, plus the 105-543 test example | Paul Heckbert (Label.c); repository kept by Eric Haines | [free to use in any program; the code text may not be resold as one's own](https://github.com/erich666/GraphicsGems/blob/master/LICENSE.md) |
| [d3-scale](https://github.com/d3/d3-scale) 4.0.3 | method from | Band step and bandwidth formula | Mike Bostock | [ISC](https://github.com/d3/d3-scale/blob/v4.0.3/LICENSE) |
| [d3-scale](https://github.com/d3/d3-scale) 4.0.3 | interface modelled on | linear, log, band and threshold scales | Mike Bostock | [ISC](https://github.com/d3/d3-scale/blob/v4.0.3/LICENSE) |
| [scales (R)](https://cran.r-project.org/package=scales) 1.4.0 | interface modelled on | linear, log, band and threshold scales | Hadley Wickham, Thomas Lin Pedersen, Dana Seidel | [MIT](https://cran.r-project.org/package=scales) |

Publications and standards:

- Heckbert, P. S. (1990). Nice Numbers for Graph Labels. In A. S. Glassner (ed.), Graphics Gems, Academic Press, 61-63. <https://github.com/erich666/GraphicsGems/blob/master/gems/Label.c> — Nice-number tick algorithm.

Expected values in the tests: formulas the writing agent coded itself in plain Python, not the credited programs; for `nice_test.ail`, the compiled `Label.c`. The 105 to 543 example is from Heckbert (1990).

AI agents wrote this code. `nicenum` was written from `Label.c`. For the rest, the saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/scales) holds the same list for programs.

## Third-party notices

### Graphics Gems

`nice.ail` is ported from `nicenum` in `Label.c` by Paul Heckbert. `ticks.ail` uses it for the tick step and nice domain. The package adds reversed and equal bounds, whole-number tick multiples and a cap on the number of ticks.

```text
This code repository predates the concept of Open Source, and predates most licenses along such lines. As such, the official license truly is:

EULA: The Graphics Gems code is copyright-protected. In other words, you cannot claim the text of the code as your own and resell it. Using the code is permitted in any program, product, or library, non-commercial or commercial. Giving credit is not required, though is a nice gesture. The code comes as-is, and if there are any flaws or problems with any Gems code, nobody involved with Gems - authors, editors, publishers, or webmasters - are to be held responsible. Basically, don't be a jerk, and remember that anything free comes with no guarantee.
```
