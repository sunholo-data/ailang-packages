# Changelog — sunholo/csv

## 0.1.0

Initial pure Layer 1 release of `sunholo/csv`:

- `CsvOptions` with `defaultOptions()` (RFC 4180 CSV) and `tsvOptions()` (tab-delimited), using `{ defaultOptions() | field: val }` record-update idiom.
- Strict RFC 4180 parser (`parse`, `parseWith`) returning `Result[[[string]], CsvError]` handling escaped quotes (`""`), embedded commas, embedded LF/CRLF/CR inside quoted fields, unquoted CRLF/LF/CR line endings, optional `trimFields`, optional `skipEmptyLines`, and structured `UnclosedQuote(line, col)` / `UnexpectedQuote(line, col)` / `InvalidOption(msg)` errors.
- Header record mapper (`parseRecords`, `parseRecordsWith`) returning `Result[[Map[string, string]], CsvError]`.
- RFC 4180 writer (`needsQuoting`, `escapeField`, `stringify`, `stringifyWith`) with CRLF record termination and minimal quoting matching Python `csv.writer`.
- Join-semilattice column type inference (`ColumnType`, `mergeColumnType`, `inferCellType`, `inferColumnType`, `inferSchema`).
- Frozen Python `csv` oracle test vectors, error/boundary tests, and round-trip/lattice property tests.
