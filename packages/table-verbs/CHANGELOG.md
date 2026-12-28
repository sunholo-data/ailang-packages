# Changelog — sunholo/table_verbs

## 0.1.0

Initial pure Layer 2 release of `sunholo/table_verbs` built on `sunholo/table_core`:

- Selection and filtering: `selectCols` (named to avoid AILANG reserved keyword `select`), `drop`, `filterRows`, `filterRowsBy`, `filterRowsMap`.
- Transformation and ordering: `mutate`, `arrange` (multi-key stable sort with deterministic NA-last placement), `distinct`, `cellKey`, `rowKey`, `compareCells`.
- Aggregation: `TableGroups`, `AggOp` (`AggCount`, `AggSum`, `AggMean`, `AggMin`, `AggMax`), `AggSpec`, `groupBy`, `summarize`.
- Relational joins (SQL NULL semantics — `VNull` keys never match): `innerJoin`, `leftJoin`, `semiJoin`, `antiJoin` with `"_y"` suffix disambiguation on colliding non-key right columns.
