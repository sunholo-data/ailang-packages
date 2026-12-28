# sunholo/table_reshape

Pure Layer 2 `tidyr`-style table reshaping built on `sunholo/table_core` (`[effects] max = []`).

## Install & Import

```ailang
import pkg/sunholo/table_reshape/reshape (
  pivotLonger, pivotWider,
  separate, unite,
  fillDown, fillUp,
  dropNa, replaceNa
)
```

## Key Semantics

- **`pivotLonger(tbl, cols, namesTo, valuesTo)`**: Validates `cols` is non-empty, unique, exists, and all columns share the same `ColType`. Keeps non-`cols` as ID columns, rejects collisions with `namesTo`/`valuesTo`, and unpivots outer-by-row, inner-by-`cols`.
- **`pivotWider(tbl, idCols, namesFrom, valuesFrom)`**: Preserves first-seen ID row order and first-seen pivoted column name order. Rejects `VNull` keys in `namesFrom`, duplicate `(id, name)` pairs, and collisions between pivoted names and `idCols`. Missing `(id, name)` cells become `VNull`.
- **`separate(tbl, col, into, sep)`**: Splits a `TStr` column on `sep` at most `length(into) - 1` times (trailing text stays in the last column; short splits pad with `VNull`). `VNull` cells produce `VNull` across all `into` columns. Inserts new columns at `col`'s position.
- **`unite(tbl, newCol, cols, sep)`**: Joins formatted cells (`formatCell`, so `VNull` renders as `"NA"`) with `sep` and inserts `newCol: TStr` at the position of the first column in `cols`.
- **`fillDown` / `fillUp`**: LOCF / NOCB within a single column; leading `None`s (for `fillDown`) and trailing `None`s (for `fillUp`) remain `None`.
- **`dropNa(tbl, cols)`**: Drops rows where any column in `cols` is `VNull` (`cols == []` checks all columns).
- **`replaceNa(tbl, col, replacement)`**: Replaces `VNull` entries in `col` with `replacement`, validating `replacement` matches `col`'s `ColType`.

## Effects & Limitations

- `[effects] max = []` — 100% pure.
- Only depends on `sunholo/table_core` (local relative path dependency during pre-publish development).

## Validation

```bash
cd packages/table-reshape
ailang lock
ailang check --package .
ailang check --strict-bytecode reshape.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --no-run --strict .
HOME=/tmp ailang pkg tree
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [tidyr (R)](https://cran.r-project.org/package=tidyr) 1.3.2 | interface modelled on | Names and behaviour of the pivot, separate, unite, fill and missing-value verbs | Hadley Wickham, Davis Vaughan, Maximilian Girlich | [MIT](https://cran.r-project.org/package=tidyr) |

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/table-reshape) holds the same list for programs.
