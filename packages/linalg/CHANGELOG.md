# Changelog

## 0.1.0

Initial release of `sunholo/linalg`:
- Shared types and Z3-verifiable shape/tolerance helpers (`sunholo/linalg/types`): `LinalgError` (`SingularMatrix`, `NotPositiveDefinite`, `DimensionMismatch`, `NotConverged`), `LuResult`, `QrResult`, `EigenResult`, `SvdResult`, `isSquareDims`, `isTallOrSquare`, `isValidTol`, `minDim`.
- Direct factorizations and solvers (`sunholo/linalg/decomp`): partial-pivoted `lu`, `det`, `solve`, `inv`, SPD `cholesky`, thin Householder `qr`, and `leastSquares`.
- Spectral decompositions (`sunholo/linalg/spectral`): symmetric cyclic Jacobi `eigenSymmetric`, one-sided Jacobi thin `svd`, `rank`, and 2-norm `cond`.
- Frozen Python reference oracle tests and residual/orthogonality property tests (`||Ax - b|| < 1e-9`, `Q^T Q == I`, `L L^T == A`, `U diag(s) V^T == A`).
