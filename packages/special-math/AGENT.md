# sunholo/special_math

Pure special mathematical functions built on Core-1 `std/math.{lgamma, erf, erfc, isInf, isFinite, copysign}`. Zero external package dependencies and zero effects (`[effects] max = []`).

## Modules

- `sunholo/special_math/gamma` — `clampUnit`, `gamma`, `lbeta`, `beta`, `logFactorial`, `logChoose`, `incGammaP`, `incGammaQ`, `incBeta`.
- `sunholo/special_math/bessel` — `besselAbs`, `besselJ0`, `besselJ1`.
- `sunholo/special_math/normal` — `clampProb`, `normalCdf`, `normalInvCdf`, `erfInv`.

## Signatures & Conventions

### `sunholo/special_math/gamma`

| Symbol | Signature | Notes |
|--------|-----------|-------|
| `clampUnit` | `(float) -> float` | Clamps to `[0.0, 1.0]` |
| `gamma` | `(float) -> float` | Exact for integers `1..21`, `exp(lgamma(x))` for `x > 0`, Euler reflection with range reduction for negative non-integers, `NaN` at non-positive integer poles |
| `lbeta` | `(float, float) -> float` | `lgamma(a) + lgamma(b) - lgamma(a + b)` for `a, b > 0` |
| `beta` | `(float, float) -> float` | `exp(lbeta(a, b))` for `a, b > 0` |
| `logFactorial` | `(int) -> float` | `lgamma(n + 1)` for `n >= 0`, `NaN` for `n < 0` |
| `logChoose` | `(int, int) -> float` | `NaN` for `n < 0`, `-Inf` for `k < 0` or `k > n` |
| `incGammaP` | `(float, float) -> float` | Regularized lower incomplete gamma `P(a, x)` via series (`x < a + 1`) / Lentz CF (`x >= a + 1`) |
| `incGammaQ` | `(float, float) -> float` | Regularized upper incomplete gamma `Q(a, x) = 1 - P(a, x)` (direct Lentz CF in right tail) |
| `incBeta` | `(float, float, float) -> float` | Regularized incomplete beta `I_x(a, b)` — argument order `(a, b, x)` matching Numerical Recipes & `scipy.special.betainc` |

### `sunholo/special_math/bessel`

| Symbol | Signature | Notes |
|--------|-----------|-------|
| `besselAbs` | `(float) -> float` | Non-negative magnitude helper |
| `besselJ0` | `(float) -> float` | Series (`|x| <= 2`), Miller backward recurrence (`2 < |x| <= 30`), Hankel asymptotic (`|x| > 30`) |
| `besselJ1` | `(float) -> float` | Same hybrid algorithm, odd symmetry `J1(-x) == -J1(x)` |

### `sunholo/special_math/normal`

| Symbol | Signature | Notes |
|--------|-----------|-------|
| `clampProb` | `(float) -> float` | Clamps to `[0.0, 1.0]` |
| `normalCdf` | `(float) -> float` | `0.5 * erfc(-x / sqrt(2))` — preserves relative accuracy in extreme left tails |
| `normalInvCdf` | `(float) -> float` | Acklam rational approximation + 2 Halley polish steps |
| `erfInv` | `(float) -> float` | Central region via `normalInvCdf` + Halley on `erf`; tail region (`|y| > 0.7`) via `erfc` + Halley |

## Effects & Limitations

- `[effects] max = []`: 100% pure (`! {}`).
- Requires AILANG `>=1.7.0` (Core-1 `std/math`: `isInf`, `isFinite`, `copysign`, `lgamma`, `erf`, `erfc`); `ailang.toml` stays `>=1.6.4` during local dev against `v1.6.4-72` (`PUB027` expected until `v1.7.0` stdlib ledger tag).
- `incGammaP` / `incGammaQ` / `incBeta` cap Lentz CF / series at 5000 iterations with tolerance `1e-15`.
- `gamma(-175.5)` is near subnormal float64 precision (`~2e-319`), tested with relative tolerance `1e-3`.

## Validation

```bash
ailang check --package .
ailang check --strict-bytecode gamma.ail
ailang check --strict-bytecode bessel.ail
ailang check --strict-bytecode normal.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
ailang disasm gamma.ail
ailang disasm bessel.ail
ailang disasm normal.ail
```

## Credits & Inspiration

Design and numerical methods inspired by `scipy.special`, R `stats`, *Numerical Recipes* (`incBeta` argument order `(a, b, x)`), W. Lentz's modified continued fraction algorithm (`incGammaP`, `incGammaQ`, `incBeta`), J. C. P. Miller's backward recurrence and Hankel asymptotic expansions (`besselJ0`, `besselJ1`), and Peter Acklam's normal quantile approximation with Halley polish (`normalInvCdf`).

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
