# sunholo/table_verbs

Pure Layer 2 `dplyr`-style relational verbs built on `sunholo/table_core` (`[effects] max = []`).

## Install & Import

```ailang
import pkg/sunholo/table_verbs/verbs (
  SortKey, AggOp, AggCount, AggSum, AggMean, AggMin, AggMax, AggSpec, TableGroups,
  cellKey, rowKey, compareCells,
  selectCols, drop, filterRows, filterRowsBy, filterRowsMap,
  mutate, arrange, distinct, groupBy, summarize
)
import pkg/sunholo/table_verbs/join (
  innerJoin, leftJoin, semiJoin, antiJoin
)
```

## Key Semantics

- **`selectCols` naming**: Named `selectCols` because `select` is a reserved keyword in AILANG.

- **NA placement in `arrange`**: `VNull` always sorts **last** in both ascending and descending order (matches `pandas.sort_values(na_position="last")` and R `dplyr::arrange`). Sorting is stable.
- **Canonical keys (`cellKey` / `rowKey`)**: Type-tagged and length-prefixed (`"N"`, `"I:42"`, `"F:3.5"`, `"S:5:hello"`, `"B:true"`) joined with `"\x1f"` so `VInt(1)`, `VStr("1")`, and `VNull` never collide during `distinct`, `groupBy`, or joins.
- **`groupBy` / `summarize`**: Preserves first-seen group order. `AggCount` counts all rows when `spec.col == ""` or `spec.col == "*"`, and non-null cells in `spec.col` otherwise. `AggSum` / `AggMean` coerce `VInt` and `VFloat` to `float` (`AggSum` returns `0.0` on all-null groups; `AggMean` returns `VNull`). `AggMin` / `AggMax` preserve the column's `ColType` and return `VNull` on all-null groups.
- **Join NULL semantics**: SQL/DuckDB/Polars style — rows containing `VNull` in any `by` key column do not match across tables. In `leftJoin`, unmatched left rows (including null-key rows) are retained with `VNull` right columns. In `antiJoin`, null-key left rows are retained. Colliding non-key columns from the right table are suffixed with `"_y"`.

## Effects & Limitations

- `[effects] max = []` — 100% pure.
- Only depends on `sunholo/table_core` (local relative path dependency during pre-publish development).

## Validation

```bash
cd packages/table-verbs
ailang lock
ailang check --package .
ailang check --strict-bytecode verbs.ail
ailang check --strict-bytecode join.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --no-run --strict .
HOME=/tmp ailang pkg tree
```

## Credits & Inspiration

Relational verb vocabulary (`selectCols`, `filterRows`, `mutate`, `arrange`, `distinct`, `groupBy`/`summarize`, and SQL-NULL-semantics joins) inspired by R `dplyr`, `pandas`, and `polars`.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
