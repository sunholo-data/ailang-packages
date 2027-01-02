# Changelog

## 0.1.3

- Perf: eliminated per-element `Array.set` copies inside `forwardSubLoop`, `backSubLoop`, and `cholRowLoop` (Cholesky now commits one `updateMany` per row: $O(n^3)$ instead of $O(n^4)$; triangular solves accumulate via lists with zero `Array.set` copies).
- Fix: `lu`, `det`, `solve`, and `inv` now scale the singularity pivot threshold by `min(rowScale, colScale)` (tracking row scales through elimination) instead of a single matrix-wide `maxAbs`. Badly scaled nonsingular matrices such as `diag(1e-20, 1)` now solve to `(1, 1)` and return `det = 1e-20` instead of `Err(SingularMatrix)` / `0.0`, while badly scaled and numerically singular matrices are still rejected. `det` also rejects matrices containing `NaN` or `Inf` instead of returning `Ok(0.0)`.
- Fix: `svd` (and consequently `rank` and `cond`) now computes column norms with `hypot`, unit-scaled column cosines, and bounded norm-ratio Jacobi rotations instead of raw `dot(col, col)` squares. Matrices at extreme scales (`1e200`, `1e-200`) and mixed column scales now converge to orthonormal `U`, `Vt` and accurate singular values instead of skipping rotations on overflow/underflow. `eigenSymmetric` also uses `hypot` for Jacobi angle computation.
- No signature changes. Found by this repo's reference-checks (`reference-checks/RESULTS.md`).

## 0.1.2

Credits and documentation only; the code is the same as in 0.1.1. Uses `sunholo/ndarray` 0.1.2.

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs.

## 0.1.1

- `qr` and `leastSquares` take O(m n^2) time and O(m n) memory instead of O(m^2 n) and O(m^2). `qr` builds the thin `Q` directly rather than cutting it out of an m x m matrix, and `leastSquares` applies the reflections to `b` without forming `Q`. Signatures, error cases and the sign of `R`'s diagonal are unchanged; results can differ in the last digits.
- Fix: `qr` and `leastSquares` returned NaN or wrong finite values, as `Ok`, when squaring a column's entries overflowed or underflowed (entries around 1e200 or 1e-200).
- Requires AILANG >= 1.7.0, now declared in the manifest.

## 0.1.0

Initial release of `sunholo/linalg`:
- Shared types and Z3-verifiable shape/tolerance helpers (`sunholo/linalg/types`): `LinalgError` (`SingularMatrix`, `NotPositiveDefinite`, `DimensionMismatch`, `NotConverged`), `LuResult`, `QrResult`, `EigenResult`, `SvdResult`, `isSquareDims`, `isTallOrSquare`, `isValidTol`, `minDim`.
- Direct factorizations and solvers (`sunholo/linalg/decomp`): partial-pivoted `lu`, `det`, `solve`, `inv`, SPD `cholesky`, thin Householder `qr`, and `leastSquares`.
- Spectral decompositions (`sunholo/linalg/spectral`): symmetric cyclic Jacobi `eigenSymmetric`, one-sided Jacobi thin `svd`, `rank`, and 2-norm `cond`.
- Frozen Python reference oracle tests and residual/orthogonality property tests (`||Ax - b|| < 1e-9`, `Q^T Q == I`, `L L^T == A`, `U diag(s) V^T == A`).
