# Changelog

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
