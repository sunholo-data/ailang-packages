# sunholo/linalg — Agent Guide

Layer 2 pure dense linear algebra package built on `sunholo/ndarray` (`[effects] max = []`).

> Requires AILANG >= 1.7.0 (`std/array` bulk operations and Core-1 `std/math`), declared in `ailang.toml`. Note `PUB015` when staging smoke checks with unpublished local path deps (run `_smoke.ail` directly via `ailang run --entry main _smoke.ail`).

## Import Paths

```ailang
import pkg/sunholo/linalg/types (LinalgError, SingularMatrix, NotPositiveDefinite, DimensionMismatch, NotConverged, LuResult, QrResult, EigenResult, SvdResult, isSquareDims, isTallOrSquare, isValidTol, minDim)
import pkg/sunholo/linalg/decomp (lu, det, solve, inv, cholesky, qr, leastSquares)
import pkg/sunholo/linalg/spectral (eigenSymmetric, svd, rank, cond)
```

## Algorithms & Guarantees

- `lu(a)`: partial-pivoted LU (`P * A = L * U`), returns `Err(SingularMatrix)` when a pivot is `<= 1e-14 * min(rowScale, colScale)` (scaling per row and column so badly scaled nonsingular matrices such as `diag(1e-20, 1)` factor cleanly while singular matrices remain rejected).
- `det(a)`: `sign * prod(diag(U))`; returns `Ok(0.0)` on singular square matrices and `Err(SingularMatrix)` on non-finite entries.
- `solve(a, b)`: single LU factorization + forward/backward substitution.
- `inv(a)`: single LU factorization + column-by-column solve against identity.
- `cholesky(a)`: lower-triangular `L` with `L * L^T == A`; verifies symmetry within `1e-10` and positive diagonal entries.
- `qr(a)`: thin Householder QR (`m >= n`) returning orthonormal `Q` (`m x n`) and upper-triangular `R` (`n x n`). O(m n^2) time and O(m n) memory; no m x m matrix is formed. `R[k][k]` has the opposite sign to the entry it replaces.
- `leastSquares(a, b)`: solves `min ||Ax - b||_2` via Householder QR, applying the reflections to `b` instead of forming `Q`; use it rather than `qr` when only the solution is needed.
- `eigenSymmetric(a, maxSweeps, tol)`: cyclic Jacobi eigendecomposition returning eigenvalues sorted descending and orthonormal eigenvectors (`A * V == V * diag(values)`).
- `svd(a)`: scale-free one-sided Jacobi thin SVD (uses `hypot` column norms and normalized cosines to avoid squaring overflow/underflow at extreme or mixed scales such as `1e200` and `1e-200`), handles both `m >= n` and `m < n`, returns `U` (`m x k`), `s` (`k`, descending `>= 0`), `Vt` (`k x n`).
- `rank(a, tol)`: counts singular values strictly above `tol` (or `max(m, n) * eps * s_max` when `tol <= 0.0`).
- `cond(a)`: 2-norm condition number `s_max / s_min` (`Err(SingularMatrix)` when `s_min == 0.0` or matrix is empty).

## Validation

```sh
ailang lock
ailang check --package .
ailang check --strict-bytecode types.ail
ailang check --strict-bytecode decomp.ail
ailang check --strict-bytecode spectral.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --no-run --strict .
HOME=/tmp ailang pkg tree
ailang disasm --relax-modules decomp.ail
ailang disasm --relax-modules spectral.ail
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [NumPy](https://github.com/numpy/numpy) 2.5.5 | interface modelled on | Function names of numpy.linalg | NumPy Developers | [BSD-3-Clause](https://github.com/numpy/numpy/blob/v2.5.5/LICENSE.txt) |
| [SciPy](https://github.com/scipy/scipy) 1.18.1 | interface modelled on | Function names of scipy.linalg | SciPy Developers; Enthought, Inc. | [BSD-3-Clause](https://github.com/scipy/scipy/blob/v1.18.1/LICENSE.txt) |

Publications and standards:

- Golub, G. H. and Van Loan, C. F. Matrix Computations. Johns Hopkins University Press. — LU, Cholesky, QR and Jacobi methods.
- Householder, A. S. (1958). Unitary triangularization of a nonsymmetric matrix. Journal of the ACM 5(4), 339-342. <https://doi.org/10.1145/320941.320947> — Householder QR.

Expected values in the tests: formulas the writing agent coded itself in plain Python, not the credited programs.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/linalg) holds the same list for programs.
