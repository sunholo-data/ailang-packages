# sunholo/table_clean

Pure Layer 2 `janitor`-style table cleaning, frequency tabulations, and schema comparison built on `sunholo/table_core` (`[effects] max = []`).

## Install & Import

```ailang
import pkg/sunholo/table_clean/clean (
  SchemaDiff,
  cleanName, cleanNames,
  removeEmptyRows, removeEmptyCols, dedupRows,
  tabyl, crosstab, compareSchemas
)
```

## Key Semantics

- **`cleanName(raw)`**: Splits camelCase and acronyms (`fooBar` -> `foo_bar`, `HTTPCode` -> `http_code`), collapses non-ASCII-alphanumeric runs to `_`, lowercases ASCII letters, trims leading/trailing `_`, prefixes `"x_"` if the result begins with a digit, and falls back to `"col"` if empty. Idempotent: `cleanName(cleanName(s)) == cleanName(s)`.
- **`cleanNames(tbl)`**: Applies `cleanName` to every column and resolves duplicates sequentially using `_2`, `_3`, ... against all already-assigned names.
- **`removeEmptyRows` / `removeEmptyCols`**: Drops rows or columns whose entries are all `VNull`.
- **`dedupRows(tbl, keyCols)`**: Retains the first occurrence of each distinct typed key across `keyCols` (all columns if `keyCols == []`).
- **`tabyl(tbl, col)`**: Returns `[col, "n", "percent", "valid_percent"]` in first-seen value order (with `VNull` last if present). `valid_percent` is `VNull` for the `VNull` row and `n / nonNullTotal` for present values (matching R `janitor::tabyl`).
- **`crosstab(tbl, rowCol, colCol)`**: Returns 2-way contingency counts `[rowCol, ...colValues]` (`TInt`), rendering missing `colCol` values as `"NA"` (disambiguated as `"NA_"` if a literal `"NA"` column already exists).
- **`compareSchemas(t1, t2)`**: Partitions columns into `onlyLeft`, `onlyRight`, `typeMismatch`, and `matching`.

## Effects & Limitations

- `[effects] max = []` — 100% pure.
- Only depends on `sunholo/table_core` (local relative path dependency during pre-publish development).

## Validation

```bash
cd packages/table-clean
ailang lock
ailang check --package .
ailang check --strict-bytecode clean.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --no-run --strict .
HOME=/tmp ailang pkg tree
```

## Credits & Inspiration

Table-cleaning helpers (`cleanName`/`cleanNames`, `removeEmptyRows`, `removeEmptyCols`, `dedupRows`, `tabyl`, `crosstab`, and `compareSchemas`) inspired by R `janitor` and `pyjanitor`.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
