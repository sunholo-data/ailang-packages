# Changelog

## 0.2.0

- `incGammaP`, `incGammaQ` and `incBeta` are now ports of the Cephes Math Library as kept in SciPy 1.18.1 (BSD-3-Clause, with coefficients from Boost.Math, BSL-1.0). They are in the new module `sunholo/special_math/incomplete` and can still be imported from `gamma`. Tail values and large parameters are more accurate than in 0.1.0.
- `incomplete_test.ail` holds results printed by SciPy 1.18.1; `tools/compare_scipy.py` in the repository produces them.
- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: the Python 3.14.5 `math` module and the writing agent's own 60-digit decimal code; SciPy 1.18.1 was run only for `incomplete_test.ail`.

## 0.1.0 (withdrawn)

Initial release of `sunholo/special_math`:
- Gamma and beta family (`sunholo/special_math/gamma`): `gamma`, `lbeta`, `beta`, `logFactorial`, `logChoose`, `incGammaP`, `incGammaQ` (series / modified Lentz continued fraction), `incBeta` (modified Lentz CF with symmetry), plus pure helper `clampUnit`.
- Bessel functions (`sunholo/special_math/bessel`): `besselJ0`, `besselJ1` (power series for `|x| <= 2`, Miller backward recurrence with Neumann normalization for `2 < |x| <= 30`, Hankel asymptotic expansion for `|x| > 30`).
- Normal and inverse error functions (`sunholo/special_math/normal`): `normalCdf` (via `std/math.erfc`), `normalInvCdf` (Acklam rational approximation + Halley polish), `erfInv` (tail-accurate inversion with Halley polish).
- Frozen high-precision Python 3 (60-digit `decimal` / `math`) oracle test vectors across small, medium, zero-crossing, and tail regimes plus algebraic identities and round-trip properties.
