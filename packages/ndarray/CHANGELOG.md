# Changelog

## 0.1.2

Credits and documentation only; the code is the same as in 0.1.1.

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs.

## 0.1.1

- `dot`, `matvec`, `matmul`, `add`, `sub`, `mulElem` and `scale` use the bulk `std/array` operations and run much faster. Results are bit-for-bit the same, and so are the error cases.
- Requires AILANG >= 1.7.0 (`std/array.{matvec, matmul}`).

## 0.1.0

Initial release of `sunholo/ndarray`:
- Pure row-major 2D dense `Matrix = { rows: int, cols: int, data: Array[float] }` and typed `ShapeError` ADT (`InvalidDim`, `OutOfBounds`, `ShapeMismatch`, `RaggedRows`, `NotSquare`, `EmptyInput`).
- Constructors and conversions: `zeros`, `ones`, `fill`, `eye`, `diag`, `fromRows`, `toRows`, `fromFlat`.
- Accessors and shape transforms: `get`, `set`, `row`, `col`, `slice`, `reshape`, `transpose`.
- Elementwise and scalar ops: `add`, `sub`, `mulElem`, `scale`.
- Linear algebra and reductions (tail-recursive over `Array[float]`): `dot`, `matvec`, `matmul`, `trace`, overflow-safe `frobeniusNorm`, `rowSums`, `colSums`, `rowMeans`, `colMeans`, `outer`.
- Scalar Z3-verifiable shape/index helpers: `validDims`, `inBounds`, `flatIndex`, `isValidMatrix`.
- Frozen Python reference oracle tests and algebraic property tests (`(A^T)^T == A`, `I * A == A`, linearity, transpose of product).
