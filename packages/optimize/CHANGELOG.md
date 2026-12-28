# Changelog

## 0.2.0

- `brentRoot` and `brentMin` are now ports of SciPy 1.18.1 (`brentq` and `minimize_scalar(method="bounded")`, BSD-3-Clause). They are in the new module `sunholo/optimize/brent` and can still be imported from `opt1d`. Results agree within the tolerance; iteration counts can differ from 0.1.0.
- `brentRoot` returns the evaluated point with the smallest |f| when it reaches the iteration limit.
- `brent_test.ail` holds results printed by SciPy 1.18.1; `tools/compare_scipy.py` in the repository produces them.
- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs.

## 0.1.0 (withdrawn)

Initial release of `sunholo/optimize`:
- Shared configuration and types (`sunholo/optimize/config`): `StopReason`, `OptConfig`, `OptResult[a]`, `defaultOptConfig`, `isValidConfig`, `isValidBracket`, `finiteDiffGrad`, `vecDot`, `vecNorm`.
- 1D root-finding and minimization (`sunholo/optimize/opt1d`): `bisect`, `brentRoot`, `newton1d`, `goldenSection`, `brentMin`.
- Multivariate minimization (`sunholo/optimize/multivar`): `nelderMead`, `gradientDescent`, `bfgs` (supporting either central finite-difference or user-supplied analytical gradient via `Option[Array[float] -> Array[float]]`).
- Frozen Python reference oracle tests (Dottie cosine fixed point, cubic root, 1D quartic & trigonometric minima, Rosenbrock, Himmelblau, Booth, 3D quadratic) and property tests.
