# Changelog — sunholo/table_clean

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.
- Uses `sunholo/table_core` 0.1.1.

## 0.1.0

Initial pure Layer 2 release of `sunholo/table_clean` built on `sunholo/table_core`:

- Name normalization: `cleanName` (snake_case, camelCase/acronym splitting, leading-digit `"x_"` prefix, empty fallback `"col"`), `cleanNames` (deterministic `_2`, `_3`, ... collision deduplication).
- Cleaning and deduplication: `removeEmptyRows`, `removeEmptyCols`, `dedupRows` (first-seen retention with collision-free typed keys).
- Frequency and contingency tables: `tabyl` (value, `n`, `percent`, `valid_percent` matching R `janitor::tabyl`), `crosstab` (2-way contingency counts with `"NA"` bucket when missing values appear).
- Schema comparison: `SchemaDiff` and `compareSchemas`.
