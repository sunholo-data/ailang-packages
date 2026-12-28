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

- `lu(a)`: partial-pivoted LU (`P * A = L * U`), returns `Err(SingularMatrix)` when a pivot is `<= 1e-14 * maxAbs`.
- `det(a)`: `sign * prod(diag(U))`; returns `Ok(0.0)` on singular square matrices.
- `solve(a, b)`: single LU factorization + forward/backward substitution.
- `inv(a)`: single LU factorization + column-by-column solve against identity.
- `cholesky(a)`: lower-triangular `L` with `L * L^T == A`; verifies symmetry within `1e-10` and positive diagonal entries.
- `qr(a)`: thin Householder QR (`m >= n`) returning orthonormal `Q` (`m x n`) and upper-triangular `R` (`n x n`). O(m n^2) time and O(m n) memory; no m x m matrix is formed. `R[k][k]` has the opposite sign to the entry it replaces.
- `leastSquares(a, b)`: solves `min ||Ax - b||_2` via Householder QR, applying the reflections to `b` instead of forming `Q`; use it rather than `qr` when only the solution is needed.
- `eigenSymmetric(a, maxSweeps, tol)`: cyclic Jacobi eigendecomposition returning eigenvalues sorted descending and orthonormal eigenvectors (`A * V == V * diag(values)`).
- `svd(a)`: one-sided Jacobi thin SVD (avoids squaring condition number of `A^T A`), handles both `m >= n` and `m < n`, returns `U` (`m x k`), `s` (`k`, descending `>= 0`), `Vt` (`k x n`).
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

## Credits & Inspiration

API inspired by `numpy.linalg` and `scipy.linalg`, implementing Golub & Van Loan (*Matrix Computations*) algorithms for LU with partial pivoting, Cholesky factorization, Householder (1958) QR, symmetric Jacobi (1846) eigendecomposition, and one-sided Jacobi thin SVD.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
