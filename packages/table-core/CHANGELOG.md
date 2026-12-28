# Changelog — sunholo/table_core

## 0.1.0

Initial pure Layer 2 release of `sunholo/table_core`:

- Typed nullable columnar representation (`ColType`, `CellValue`, `Column`, `NamedColumn`, `Table`, `TableError`) using `Array[Option[T]]` so validity-mask length drift is unrepresentable.
- Construction and validation: `empty`, `fromColumns` (checks equal column lengths and unique names), `fromRows` (validates unique schema names, row widths, and cell types against `ColType`).
- Inspection and O(1) name/index access: `rowCount`, `colCount`, `colNames`, `schema`, `hasColumn`, `columnIndex`, `getColumn`, `getCell`, `getRow`, `isValidTable`.
- Row subsetting: `head`, `tail`, `sliceRows`, `takeRows`.
- Column manipulation: `addColumn`, `replaceColumn`, `dropColumn`, `renameColumn`.
- Combination and export: `bindRows`, `bindCols`, `toNamedColumns`, `toRows`, `toStringRows`, `toStringRowsWith`, `toStringGrid`, `toStringGridWith`.
- Column helpers: `colInt`, `colFloat`, `colStr`, `colBool`, `colIntDense`, `colFloatDense`, `colStrDense`, `colBoolDense`, `emptyColumn`, `colType`, `colTypeName`, `colLength`, `colCellAt`, `nullCount`, `nonNullCount`, `cellType`, `isCellNull`, `formatCell`, `formatCellWith`, `formatError`.
