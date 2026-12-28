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
- `stringify(rows: [[string]]) -> string ! {}` — RFC 4180 minimal quoting, CRLF (`\r\n`) record terminator (matches Python `csv.writer`).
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

## Credits & Inspiration

CSV/TSV parsing, minimal-quoting serialization, header-to-record mapping, and column type inference are inspired by **Python `csv`**, **R readr**, and **RFC 4180**.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
