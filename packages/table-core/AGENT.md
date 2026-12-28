# sunholo/table_core

Pure Layer 2 columnar `Table` foundation (`pandas` / `polars` / `tibble` core) with zero external package dependencies (`[effects] max = []`).

## Column Representation Choice

Columns use `Array[Option[T]]` rather than parallel `(Array[T], Array[bool])` validity masks:

```ailang
export type Column =
  | ColInt(Array[Option[int]])
  | ColFloat(Array[Option[float]])
  | ColStr(Array[Option[string]])
  | ColBool(Array[Option[bool]])
```

Why `Array[Option[T]]` instead of a separate validity mask:
- **Invalid states are unrepresentable**: a separate `valid: Array[bool]` mask can drift in length from its backing `values: Array[T]`; `Array[Option[T]]` makes `colLength` a single `Array.length` call and eliminates mask-mismatch errors across callers and downstream Batch 2B packages (`table_verbs`, `table_reshape`, `table_clean`).
- **No sentinel leaks**: missing values (`None`) never carry arbitrary dummy values (`0`, `0.0`, `""`, `false`) that could leak through pattern matching.
- **Matches AILANG's runtime**: `Array[int]` and `Array[Option[int]]` are both boxed value slices today, so `Array[Option[T]]` adds zero extra array allocations while staying clean under `--strict-bytecode`.

`Table` pairs `names: [string]`, `columns: Array[Column]`, `nameIndex: Map[string, int]`, and `nrows: int` so `hasColumn`, `columnIndex`, `getColumn`, and `getCell` run in O(1) expected time.

## Install & Import

```ailang
import pkg/sunholo/table_core/types (
  ColType, TInt, TFloat, TStr, TBool,
  CellValue, VInt, VFloat, VStr, VBool, VNull,
  Column, ColInt, ColFloat, ColStr, ColBool,
  NamedColumn, Table, TableError,
  colInt, colFloat, colStr, colBool,
  colIntDense, colFloatDense, colStrDense, colBoolDense,
  emptyColumn, colType, colTypeName, colLength, colCellAt,
  nullCount, nonNullCount, cellType, isCellNull,
  formatCell, formatCellWith, formatError
)
import pkg/sunholo/table_core/table (
  empty, fromColumns, fromRows,
  rowCount, colCount, colNames, schema, hasColumn, columnIndex,
  getColumn, getCell, getRow,
  head, tail, sliceRows, takeRows,
  addColumn, replaceColumn, dropColumn, renameColumn,
  bindRows, bindCols,
  toNamedColumns, toRows, toStringRows, toStringRowsWith,
  toStringGrid, toStringGridWith, isValidTable
)
```

## Effects & Limitations

- `[effects] max = []` — 100% pure, zero external dependencies.
- `fromColumns` allows any unique column names (including `""` for headerless CSV imports) and enforces equal lengths across all columns.
- `fromRows` validates unique schema column names, exact row widths, and cell types against the declared `ColType` (`VNull` is accepted for every column type).
- `bindRows` requires identical column names, order, and `ColType`s (with an empty 0-column table acting as identity).
- `bindCols` requires equal `rowCount` and disjoint column names (with an empty 0-column table acting as identity).
- `sliceRows(t, start, stop)` uses half-open `[start, stop)` clamped to `[0, nrows]`.
- `takeRows` validates every requested index against `0 <= i < nrows` and returns `Err(RowOutOfBounds(i, nrows))` on out-of-range indices.
- `Array` update operations copy column arrays (`O(n)`), which is ideal for immutable table transforms.

## Validation

```bash
cd packages/table-core
ailang lock
ailang check --package .
ailang check --strict-bytecode types.ail
ailang check --strict-bytecode table.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits & Inspiration

Typed columnar table architecture with explicit nullable columns (`Array[Option[T]]`) inspired by `pandas` DataFrame, `polars`, and R `tibble`.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
