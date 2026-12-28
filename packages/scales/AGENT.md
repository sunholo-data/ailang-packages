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
- `bandStep(s: BandScale) -> float` / `bandwidth(s: BandScale) -> float` — exact D3 band spacing formulas.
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

- Reference oracle vectors in `scales_test.ail` were computed offline with Python 3 matching Heckbert (1990) and D3 `scaleBand` formulas.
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

## Credits & Inspiration

Linear, logarithmic, band, and threshold scale mappings are inspired by **R scales** and **D3 `d3-scale`**, with axis tick spacing and nice domains following **Paul Heckbert's *Nice Numbers for Graph Labels* (1990)**.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
