# Changelog

## Unreleased

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs.

## 0.1.0

Initial release of `sunholo/optimize`:
- Shared configuration and types (`sunholo/optimize/config`): `StopReason`, `OptConfig`, `OptResult[a]`, `defaultOptConfig`, `isValidConfig`, `isValidBracket`, `finiteDiffGrad`, `vecDot`, `vecNorm`.
- 1D root-finding and minimization (`sunholo/optimize/opt1d`): `bisect`, `brentRoot`, `newton1d`, `goldenSection`, `brentMin`.
- Multivariate minimization (`sunholo/optimize/multivar`): `nelderMead`, `gradientDescent`, `bfgs` (supporting either central finite-difference or user-supplied analytical gradient via `Option[Array[float] -> Array[float]]`).
- Frozen Python reference oracle tests (Dottie cosine fixed point, cubic root, 1D quartic & trigonometric minima, Rosenbrock, Himmelblau, Booth, 3D quadratic) and property tests.
