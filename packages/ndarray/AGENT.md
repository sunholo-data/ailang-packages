# sunholo/ndarray — Agent Guide

Layer 2 pure 1D/2D dense matrix package over row-major `Array[float]` (`[effects] max = []`, zero external package dependencies).

## Import Paths

```ailang
import pkg/sunholo/ndarray/matrix (
  Matrix, ShapeError, InvalidDim, OutOfBounds, ShapeMismatch, RaggedRows, NotSquare, EmptyInput,
  validDims, inBounds, flatIndex, isValidMatrix,
  zeros, ones, fill, eye, diag, fromRows, toRows, fromFlat,
  get, set, row, col, slice, reshape, transpose,
  add, sub, mulElem, scale,
  dot, matvec, matmul, trace, frobeniusNorm,
  rowSums, colSums, rowMeans, colMeans, outer
)
```

## Representation & Performance Notes

- Row-major flat storage: element `(r, c)` lives at index `r * cols + c`.
- `dot`, `matvec`, `matmul`, `add`, `sub`, `mulElem` and `scale` call the bulk `std/array` operations (AILANG >= 1.7.0), which sum in index order.
- The other loops (`trace`, `frobeniusNorm`, `rowSums`, `colSums`, `transpose`, `slice`, `outer`) are tail-recursive over `Array[float]` using `std/array.get` and `std/array.length` (avoiding `std/array.sum` and O(n^2) single-element `set` loops).
- In those loops, output arrays are built in reverse index order with cons (`::`) followed by a single O(n) `std/array.fromList`, avoiding extra reversals and copy-on-write overhead.
- `frobeniusNorm` uses two-pass max-abs scaling so extreme values (e.g. `3e200`, `4e200` or `3e-200`, `4e-200`) do not overflow or underflow.

## Effects & Safety

- `[effects] max = []` — 100% pure (`! {}`).
- All fallible dimension/bounds/shape operations return `Result[_, ShapeError]`.
- Empty matrices (`0 x 0`, `0 x c`, `r x 0`) are supported cleanly where mathematically well-defined; `rowMeans` returns `Err(EmptyInput(...))` when `cols == 0`, and `colMeans` returns `Err(EmptyInput(...))` when `rows == 0`.

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode matrix.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
ailang disasm matrix.ail
```

## Credits & Inspiration

Dense 1D/2D row-major matrix API and reduction conventions inspired by `NumPy` (`ndarray`) and R `matrix`, with overflow-safe scaled Frobenius norm.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
