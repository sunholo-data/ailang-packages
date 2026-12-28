# sunholo/duckdb

DuckDB query client for AILANG. Execute SQL against a local `.db` file (or `:memory:`) via the `duckdb` CLI (`std/process`), safely escape SQL literals and identifiers, build CSV/Parquet import/export SQL, and decode JSON result rows into typed values with structured `Result` errors.

## Requirements

- `duckdb` CLI on `PATH` for `query`/`schema` execution (pure `sql` and `decode` modules require no CLI or capabilities)
- Package ceiling: `--caps IO,Process,FS` (library queries need only `Process`)

## Quick start

```ailang
import pkg/sunholo/duckdb/types (openDB, SqlText, SqlInt)
import pkg/sunholo/duckdb/sql (defaultCsvOptions, quoteIdent, formatLiteral, buildCopyToCsvSql)
import pkg/sunholo/duckdb/decode (rowString, rowInt, rowFloat, rowBool)
import pkg/sunholo/duckdb/query (queryAll)

let db = openDB("data/index.db")
let safeName = formatLiteral(SqlText("O'Brien"))
let sql = "SELECT id, name, score, active FROM ${quoteIdent("people")} WHERE name = ${safeName}"

match queryAll(db, sql) {
  Err(e) => println("error: ${e}"),
  Ok(rows) => match rows {
    row :: _ => (rowString(row, "name"), rowInt(row, "id"), rowFloat(row, "score"), rowBool(row, "active")),
    [] => (Err(...), ...)
  }
}
```

## Exported modules

### `sunholo/duckdb/types` (pure)

- `DB = { path: string }`
- `QueryResult = { columns: [string], rows: [Json], rowCount: int }`
- `SqlLiteral = SqlNull | SqlBool(bool) | SqlInt(int) | SqlFloat(float) | SqlText(string)`
- `DecodeError = MissingColumn(string) | NullValue(string) | TypeMismatch(string, string, string)`
- `openDB(path: string) -> DB`

### `sunholo/duckdb/sql` (pure)

| Symbol | Description |
|--------|-------------|
| `CsvOptions` / `defaultCsvOptions()` | Options record `{ header, delimiter, quote, nullStr }` (use `{ defaultCsvOptions() \| ... }`) |
| `ParquetOptions` / `defaultParquetOptions()` | Options record `{ compression, overwrite }` (`"zstd"`, `true`) |
| `escapeSqlString(s)` | Strip NUL bytes and double single quotes (`'` -> `''`) |
| `quoteString(s)` | Return `'${escapeSqlString(s)}'` |
| `quoteIdent(ident)` | Double-quote SQL identifier, stripping NUL and doubling `"` |
| `formatLiteral(lit)` | Render `SqlLiteral` as safe SQL (`NULL`, `TRUE`/`FALSE`, int, float, `'...'`) |
| `buildCopyToCsvSql(sourceSql, path, opts)` | `COPY (...) TO '...' (FORMAT CSV, ...)` |
| `buildCopyFromCsvSql(table, path, opts)` | `COPY "..." FROM '...' (FORMAT CSV, ...)` |
| `buildReadCsvSql(path, opts)` | `SELECT * FROM read_csv('...', ...)` |
| `buildCreateTableFromCsvSql(table, path, opts)` | `CREATE OR REPLACE TABLE "..." AS SELECT * FROM read_csv(...)` |
| `buildCopyToParquetSql(sourceSql, path, opts)` | `COPY (...) TO '...' (FORMAT PARQUET, ...)` |
| `buildReadParquetSql(path)` | `SELECT * FROM read_parquet('...')` |
| `buildCreateTableFromParquetSql(table, path)` | `CREATE OR REPLACE TABLE "..." AS SELECT * FROM read_parquet(...)` |

### `sunholo/duckdb/decode` (pure)

| Symbol | Description |
|--------|-------------|
| `rowString(row, col)` / `rowStringOpt(row, col)` | Extract `string` or `Option[string]` (`Result[_, DecodeError]`) |
| `rowInt(row, col)` / `rowIntOpt(row, col)` | Extract exact `int` (accepts `JInt` and integral `JNumber`; rejects fractional) |
| `rowFloat(row, col)` / `rowFloatOpt(row, col)` | Extract `float` (accepts `JNumber` and `JInt`) |
| `rowBool(row, col)` / `rowBoolOpt(row, col)` | Extract `bool` |
| `formatDecodeError(err)` | Human-readable error message |

### `sunholo/duckdb/query` (`Process`)

- `query(db, sql)` — read-only (except `""` / `":memory:"`), returns `Result[QueryResult, string]`
- `execRaw(db, sql)` — read-write execution
- `queryAll(db, sql)`, `queryOne(db, sql)`, `scalar(db, sql)`

### `sunholo/duckdb/schema` (`Process` + pure helpers)

- `execScript(db, sql)`, `execScriptFile(db, sqlPath)`, `tableExists(db, name)` (now escaped via `quoteString`)
- `exportCsv`, `importCsv`, `exportParquet`, `importParquet`
- `limitsPrelude(memLimit, tempDir)` (pure, escaped via `quoteString`)
- `tryStrptimeChain(expr, formats)` (pure, escaped via `quoteString`)

## Validation

Pure unit tests (`sql_test.ail`, `decode_test.ail`, `query_test.ail`, `schema_test.ail`) and offline `_smoke.ail` run without requiring a live `duckdb` CLI. `integration_test.ail` tests live CLI execution when `duckdb` is available.

## Credits & Inspiration

Typed query execution, SQL literal/identifier escaping, CSV/Parquet builders, and structured row decoding are inspired by the **DuckDB** CLI/SQL interface, **R DBI**, and **RFC 4180** CSV conventions.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
