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

- **NA placement in `arrange`**: `VNull` always sorts **last** in both ascending and descending order (the default in `pandas.sort_values` and R `dplyr::arrange`). Sorting is stable.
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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [dplyr (R)](https://cran.r-project.org/package=dplyr) 1.2.1 | interface modelled on | Verb names: mutate, arrange, distinct, groupBy, summarize, semiJoin, antiJoin | Hadley Wickham, Romain François, Lionel Henry, Kirill Müller, Davis Vaughan | [MIT](https://cran.r-project.org/package=dplyr) |

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/table-verbs) holds the same list for programs.
