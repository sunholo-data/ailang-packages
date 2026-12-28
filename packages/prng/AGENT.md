# sunholo/prng

Pure deterministic PRNG (`SplitMix64`) with explicit splittable state, continuous/discrete distribution samplers, and collection resampling. Zero external package dependencies and zero effects (`[effects] max = []`).

## Modules

- `sunholo/prng/rng` — Core SplitMix64 generator and uniform primitives.
- `sunholo/prng/dist` — Continuous and discrete distribution samplers.
- `sunholo/prng/sample` — Categorical draws, Fisher-Yates shuffle, bootstrap resampling, and bulk array generators.

## Import Paths & Signatures

### `sunholo/prng/rng`

```ailang
import pkg/sunholo/prng/rng (
  Rng, fromSeed, stateOf, gammaOf, wordToUnitFloat,
  nextInt, split, nextRange, nextFloat, nextBool, nextBernoulli, clampProb
)
```

| Symbol | Signature | Notes |
|--------|-----------|-------|
| `Rng` | `type Rng = { state: int, gamma: int } deriving (Eq)` | Explicit stream state; `gamma` is always odd |
| `fromSeed` | `(int) -> Rng` | Canonical SplitMix64 stream (`gamma = -7046029254386353131`) |
| `stateOf` | `(Rng) -> int` | Current state word |
| `gammaOf` | `(Rng) -> int` | Odd stream increment |
| `wordToUnitFloat` | `(int) -> float` | Top 53 bits mapped to `[0.0, 1.0)` |
| `nextInt` | `(Rng) -> (int, Rng)` | Signed 64-bit pseudorandom word (wrapping two's complement) |
| `split` | `(Rng) -> (Rng, Rng)` | Two disjoint, freshly mixed child streams with odd gammas |
| `nextRange` | `(int, int, Rng) -> (int, Rng)` | Uniform half-open `[lo, hi)`, rejection-sampled (no modulo bias), requires `lo < hi` |
| `nextFloat` | `(Rng) -> (float, Rng)` | Uniform `[0.0, 1.0)` with 53-bit significand precision |
| `nextBool` | `(Rng) -> (bool, Rng)` | Fair coin using the top bit |
| `nextBernoulli` | `(float, Rng) -> (bool, Rng)` | Bernoulli trial, requires `0.0 <= p <= 1.0` |
| `clampProb` | `(float) -> float` | Clamps to `[0.0, 1.0]` |

### `sunholo/prng/dist`

```ailang
import pkg/sunholo/prng/dist (
  boxMullerZ0, expTransform,
  nextNormal, nextNormalWith, nextExponential,
  nextGamma, nextBeta, nextPoisson, nextBinomial
)
```

| Symbol | Signature | Algorithm & Domain |
|--------|-----------|--------------------|
| `boxMullerZ0` | `(float, float) -> float` | Requires `u1 in (0, 1]`, `u2 in [0, 1)` |
| `expTransform` | `(float, float) -> float` | `-log(1 - u) / rate`, requires `u in [0, 1)`, `rate > 0` |
| `nextNormal` | `(Rng) -> (float, Rng)` | Box-Muller `N(0, 1)` (`u1` floored at `1e-300`) |
| `nextNormalWith` | `(float, float, Rng) -> (float, Rng)` | `N(mean, stdDev)`, requires `stdDev >= 0.0` |
| `nextExponential` | `(float, Rng) -> (float, Rng)` | `Exp(rate)` (mean `1 / rate`), requires `rate > 0.0` |
| `nextGamma` | `(float, float, Rng) -> (float, Rng)` | Marsaglia-Tsang (+ Ahrens-Dieter boost for `shape < 1`), requires `shape > 0`, `scale > 0` |
| `nextBeta` | `(float, float, Rng) -> (float, Rng)` | Ratio of independent Gammas in `[0, 1]`, requires `alpha > 0`, `beta > 0` |
| `nextPoisson` | `(float, Rng) -> (int, Rng)` | Knuth (`lambda <= 30`), Hormann PTRS (`lambda > 30`), requires `lambda >= 0` |
| `nextBinomial` | `(int, float, Rng) -> (int, Rng)` | Bernoulli (`n <= 64`), Devroye waiting-time (`np <= 30`), Hormann BTRS (`np > 30`), requires `n >= 0`, `p in [0, 1]` |

### `sunholo/prng/sample`

```ailang
import pkg/sunholo/prng/sample (
  chooseCategorical, shuffle, bootstrapSample, uniformFloats, normalFloats
)
```

| Symbol | Signature | Notes |
|--------|-----------|-------|
| `chooseCategorical` | `(Array[float], Rng) -> Result[(int, Rng), string]` | `Err` on empty, negative/NaN weights, or zero total |
| `shuffle` | `(Array[a], Rng) -> (Array[a], Rng)` | Fisher-Yates; O(n^2) due to immutable `Array.set` copy-on-write |
| `bootstrapSample` | `(Array[a], int, Rng) -> Result[(Array[a], Rng), string]` | O(sampleSize) with replacement; `Err` on empty or `sampleSize < 0` |
| `uniformFloats` | `(int, Rng) -> (Array[float], Rng)` | O(count) bulk uniform `[0, 1)` array |
| `normalFloats` | `(int, Rng) -> (Array[float], Rng)` | O(count) bulk `N(0, 1)` array |

## Determinism & Tolerances

- Raw SplitMix64 integer sequences, `split` vectors, and `nextFloat` values match Python 3 / reference C implementations **bit-exactly** (0 ULP) on both the evaluator and strict bytecode VM.
- Box-Muller `nextNormal` and `nextExponential` frozen oracle tests match Python 3 `math` within `1e-12` (exact IEEE-754 `log`/`cos`/`sqrt` agreement).
- Statistical sanity tests draw `N = 2000` samples and assert sample means/variances fall within conservative analytical confidence bands (typically 4+ standard errors).
- `dist.ail` uses an internal Lanczos `logGammaPos` helper (~`1e-13` accuracy) for large-`lambda` Poisson/Binomial rejection sampling until `std/math.lgamma` (Core-1) ships.

## Validation

```bash
ailang check --package .
ailang check --strict-bytecode rng.ail
ailang check --strict-bytecode dist.ail
ailang check --strict-bytecode sample.ail
ailang test --package .
ailang pkg quality --strict .
```

## Credits & Inspiration

API scope is inspired by **Python `random`** and **`numpy.random`**. Implemented algorithms follow **Steele, Lea & Flood (2014)** (*SplitMix64*, using Stafford variant 13 mixing), **Box & Muller (1958)** (normal variates), **Marsaglia & Tsang (2000)** with **Ahrens & Dieter (1974)** boost (Gamma), **Lanczos (1964)** (log-gamma approximation), **Knuth (1969)** and **Hörmann (1993)** (*PTRS* Poisson and *BTRS* Binomial transformed rejection), **Devroye (1986)** (waiting-time Binomial), and the **Fisher-Yates** shuffle.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
