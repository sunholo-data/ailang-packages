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

- Raw SplitMix64 integer sequences, `split` vectors, and `nextFloat` values match a separately written Python 3 version **bit-exactly** (0 ULP) on both the evaluator and strict bytecode VM.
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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [NumPy](https://github.com/numpy/numpy) 2.5.5 | close to | Poisson sampler for large means (PTRS) | NumPy Developers | [BSD-3-Clause](https://github.com/numpy/numpy/blob/v2.5.5/LICENSE.txt) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | interface modelled on | Scope of the random module | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Publications and standards:

- Steele, G. L., Lea, D. and Flood, C. H. (2014). Fast splittable pseudorandom number generators. OOPSLA 2014, 453-472. <https://doi.org/10.1145/2660193.2660195> — SplitMix64.
- Hörmann, W. (1993). The transformed rejection method for generating Poisson random variables. Insurance: Mathematics and Economics 12(1), 39-45. <https://doi.org/10.1016/0167-6687(93)90997-4> — PTRS.
- Hörmann, W. (1993). The generation of binomial random variates. Journal of Statistical Computation and Simulation 46(1-2), 101-110. <https://doi.org/10.1080/00949659308811496> — BTRS.
- Box, G. E. P. and Muller, M. E. (1958). A note on the generation of random normal deviates. Annals of Mathematical Statistics 29(2), 610-611. <https://doi.org/10.1214/aoms/1177706645> — Normal sampler.
- Marsaglia, G. and Tsang, W. W. (2000). A simple method for generating gamma variables. ACM Transactions on Mathematical Software 26(3), 363-372. <https://doi.org/10.1145/358407.358414> — Gamma sampler.
- Ahrens, J. H. and Dieter, U. (1974). Computer methods for sampling from gamma, beta, Poisson and bionomial distributions. Computing 12, 223-246. <https://doi.org/10.1007/BF02293108> — Gamma sampler for shape below 1.
- Lanczos, C. (1964). A precision approximation of the gamma function. SIAM Journal on Numerical Analysis Series B 1, 86-96. <https://doi.org/10.1137/0701008> — Log-gamma approximation.
- Devroye, L. (1986). Non-Uniform Random Variate Generation. Springer. — Waiting-time binomial sampler.
- Knuth, D. E. (1969). The Art of Computer Programming, Volume 2. Addison-Wesley. — Product method for Poisson.

Expected values in the tests: formulas the writing agent coded itself in plain Python, not the credited programs.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/prng) holds the same list for programs.

## Third-party notices

### NumPy

`poissonPtrsLoop` in `dist.ail` is close to `random_poisson_ptrs` in NumPy. It was written in AILANG as a recursive function over pure SplitMix64 state, with a fallback after a fixed number of rejections.

```text
Copyright (c) 2005-2025, NumPy Developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

    * Redistributions of source code must retain the above copyright
       notice, this list of conditions and the following disclaimer.

    * Redistributions in binary form must reproduce the above
       copyright notice, this list of conditions and the following
       disclaimer in the documentation and/or other materials provided
       with the distribution.

    * Neither the name of the NumPy Developers nor the names of any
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
