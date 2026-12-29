# Changelog

## 0.3.0

- New module `sunholo/optimize/lstsq`: Levenberg-Marquardt least-squares curve fitting in the style of SciPy's `curve_fit`. `curveFit(model, xs, ys, sigmas, p0, cfg) -> FitResult` returns the fitted parameter values `p`, the weighted sum of squared residuals `fx` (chi-square), and `covariance` — the flat row-major (n x n) parameter covariance `(J^T W J)^-1 * s^2` with `s^2 = fx / (m - n)` (SciPy's `absolute_sigma=False` default), so standard errors are `sqrt(covariance[j][j])`. `sigmas` is `None` for unit weights or one sigma per point; residuals and the Jacobian are scaled by `1/sigma`. The Jacobian is central finite differences with step `fdEps * max(1, |p_k|)`; the normal-equation solve and the covariance inversion use Gaussian elimination with partial pivoting from `std/numeric`. Covariance is `None` when `m <= n` or `J^T W J` is singular.
- `multivar` gains `bfgsFull(f, x0, gradOpt, cfg) -> BfgsResult`: the BFGS result plus `invHess`, the final inverse Hessian approximation (flat row-major n x n; the identity if no update was applied). This is the "first step" toward curve_fit-style error bars via a general minimizer; `bfgs` is unchanged and delegates to the same loop.
- Frozen oracles: closed-form OLS and WLS solutions (computed in plain Python by the writing agent) for the linear `curveFit` tests, including exact covariance entries; the exponential-decay test recovers its own generating parameters; the BFGS inverse Hessian is checked against the exact `diag(1/4, 1/9)` of a separable quadratic.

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
