# sunholo/csv

Pure RFC 4180 CSV and TSV parser, writer, header record mapper, and column type inference (`[effects] max = []`, zero external dependencies).

## Install & Import

```ailang
import pkg/sunholo/csv/types (
  CsvOptions, CsvError, ColumnType,
  UnclosedQuote, UnexpectedQuote, InvalidOption,
  InferEmpty, InferInt, InferFloat, InferBool, InferString,
  defaultOptions, tsvOptions, isValidOption, validateOptions,
  formatError, columnTypeRank, mergeColumnType, columnTypeName
)
import pkg/sunholo/csv/parser (
  parse, parseWith, parseRecords, parseRecordsWith,
  needsQuoting, escapeField, stringify, stringifyWith,
  inferCellType, inferColumnType, inferSchema
)
```

Use record-update syntax for custom options:

```ailang
let opts = { defaultOptions() | delimiter: ";", trimFields: true };
let rows = parseWith(opts, "name;score\nAlice; 9.5\n");
```

## Public API

### `sunholo/csv/types`

- `type CsvOptions = { delimiter: string, quote: string, hasHeader: bool, trimFields: bool, skipEmptyLines: bool }`
- `type CsvError = UnclosedQuote(int, int) | UnexpectedQuote(int, int) | InvalidOption(string)`
- `type ColumnType = InferEmpty | InferInt | InferFloat | InferBool | InferString`
- `defaultOptions() -> CsvOptions ! {}` — comma delimiter, double-quote, `hasHeader: false`, `trimFields: false`, `skipEmptyLines: true`.
- `tsvOptions() -> CsvOptions ! {}` — `{ defaultOptions() | delimiter: "\t" }`.
- `isValidOption(opts: CsvOptions) -> bool ! {}` — true iff delimiter/quote are distinct 1-code-point non-newline strings.
- `validateOptions(opts: CsvOptions) -> Result[CsvOptions, CsvError] ! {}`
- `formatError(err: CsvError) -> string ! {}`
- `columnTypeRank(t: ColumnType) -> int ! {}` — `0..4` rank used in semilattice contracts.
- `mergeColumnType(a: ColumnType, b: ColumnType) -> ColumnType ! {}` — join-semilattice LUB (`InferEmpty` identity, `InferInt` + `InferFloat` -> `InferFloat`, else `InferString`).
- `columnTypeName(t: ColumnType) -> string ! {}`

### `sunholo/csv/parser`

- `parse(text: string) -> Result[[[string]], CsvError] ! {}`
- `parseWith(opts: CsvOptions, text: string) -> Result[[[string]], CsvError] ! {}` — returns all parsed rows (`hasHeader` is consumed by `parseRecordsWith` and `inferSchema`).
- `parseRecords(text: string) -> Result[[Map[string, string]], CsvError] ! {}`
- `parseRecordsWith(opts: CsvOptions, text: string) -> Result[[Map[string, string]], CsvError] ! {}` — maps first row headers to each data row; short rows pad missing fields with `""`, extra fields are ignored.
- `needsQuoting(opts: CsvOptions, field: string) -> bool ! {}`
- `escapeField(opts: CsvOptions, field: string) -> string ! {}`
- `stringify(rows: [[string]]) -> string ! {}` — RFC 4180 minimal quoting, CRLF (`\r\n`) record terminator (as Python `csv.writer`, except that a row holding one empty field is written as a blank line).
- `stringifyWith(opts: CsvOptions, rows: [[string]]) -> string ! {}`
- `inferCellType(cell: string) -> ColumnType ! {}` — non-finite float tokens (`"NaN"`, `"Inf"`) classify as `InferString`.
- `inferColumnType(cells: [string]) -> ColumnType ! {}`
- `inferSchema(rows: [[string]], hasHeader: bool) -> [ColumnType] ! {}`

## Effects & Limitations

- `[effects] max = []` — 100% pure, deterministic, no FS/IO dependencies.
- Operates on in-memory strings (streaming >100 MB files awaits Core-4 `std/fs` line/chunk folds).
- Strict RFC 4180 quoting: unescaped quotes inside unquoted fields and trailing characters after closing quotes return `Err(UnexpectedQuote(line, col))`; unclosed quotes return `Err(UnclosedQuote(line, col))`.
- `trimFields: true` trims only unquoted fields; quoted whitespace is preserved verbatim.
- `skipEmptyLines: true` skips unquoted blank lines while preserving quoted empty fields (`""`).

## Validation

```bash
cd packages/csv
ailang lock
ailang check --package .
ailang check --strict-bytecode types.ail
ailang check --strict-bytecode parser.ail
ailang test --package .
ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | interface modelled on | delimiter/quote options, minimal quoting, DictReader-like records | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |
| [readr (R)](https://cran.r-project.org/package=readr) 2.2.0 | interface modelled on | Guessing column types from cell text | Hadley Wickham, Jim Hester, Jennifer Bryan | [MIT](https://cran.r-project.org/package=readr) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | answers checked against | Most reader and writer test cases | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Publications and standards:

- Shafranovich, Y. (2005). Common Format and MIME Type for Comma-Separated Values (CSV) Files. RFC 4180, IETF. <https://doi.org/10.17487/RFC4180> — CSV grammar, quote doubling, CRLF records.

Expected values in the tests: Python 3.14.5 `csv`, which was run for most reader and writer cases; the rest are written by hand.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/csv) holds the same list for programs.
