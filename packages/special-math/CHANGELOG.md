# Changelog

## Unreleased

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: the Python 3.14.5 `math` module and the writing agent's own 60-digit decimal code; SciPy was not run.

## 0.1.0

Initial release of `sunholo/special_math`:
- Gamma and beta family (`sunholo/special_math/gamma`): `gamma`, `lbeta`, `beta`, `logFactorial`, `logChoose`, `incGammaP`, `incGammaQ` (series / modified Lentz continued fraction), `incBeta` (modified Lentz CF with symmetry), plus pure helper `clampUnit`.
- Bessel functions (`sunholo/special_math/bessel`): `besselJ0`, `besselJ1` (power series for `|x| <= 2`, Miller backward recurrence with Neumann normalization for `2 < |x| <= 30`, Hankel asymptotic expansion for `|x| > 30`).
- Normal and inverse error functions (`sunholo/special_math/normal`): `normalCdf` (via `std/math.erfc`), `normalInvCdf` (Acklam rational approximation + Halley polish), `erfInv` (tail-accurate inversion with Halley polish).
- Frozen high-precision Python 3 (60-digit `decimal` / `math`) oracle test vectors across small, medium, zero-crossing, and tail regimes plus algebraic identities and round-trip properties.
