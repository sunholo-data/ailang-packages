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

## What SQL can read

SQL can read the environment of the `duckdb` program with `getenv`. So `openDB` gives that program only the base variables (`PATH`, `HOME`, the
language and so on: `baseNames()` in `sunholo/worker_rpc/env`). For SQL that needs more, name it:

```ailang
import pkg/sunholo/worker_rpc/env (baseAnd)
let db = openDBWith("md:mine", baseAnd(["motherduck_token"]))
```

`InheritAll` gives it everything. SQL can also read and write files, so this is no protection against SQL from strangers. The SQL is an argument
of the program, which every user of the machine can see while it runs: don't put secrets in it.

The program is started with `sh`, `awk` and `env`. With `--process-allowlist`, name `sh`.

## Exported modules

### `sunholo/duckdb/types` (pure)

- `DB = { path: string, env: WorkerEnv }`
- `QueryResult = { columns: [string], rows: [Json], rowCount: int }`
- `SqlLiteral = SqlNull | SqlBool(bool) | SqlInt(int) | SqlFloat(float) | SqlText(string)`
- `DecodeError = MissingColumn(string) | NullValue(string) | TypeMismatch(string, string, string)`
- `openDB(path: string) -> DB`
- `openDBWith(path: string, env: WorkerEnv) -> DB`: see "What SQL can read"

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

Pure unit tests (`sql_test.ail`, `decode_test.ail`, `query_test.ail`, `schema_test.ail`) and offline `_smoke.ail` run without requiring a live `duckdb` CLI. `live_check.ail` checks what SQL can read of the environment. `integration_test.ail` tests live CLI execution when `duckdb` is available.

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [DuckDB](https://github.com/duckdb/duckdb-python) 2.0.1 | specification | SQL syntax and option names for COPY, read_csv and read_parquet, and the CLI's -json output | DuckDB Foundation | [MIT](https://github.com/duckdb/duckdb-python/blob/v2.0.1/LICENSE) |
| [DBI (R)](https://cran.r-project.org/package=DBI) 1.4.0 | interface modelled on | Idea of separate string and identifier quoting functions | R Special Interest Group on Databases, Hadley Wickham, Kirill Müller | [LGPL-2.1-or-later](https://cran.r-project.org/package=DBI) |

Publications and standards:

- Shafranovich, Y. (2005). Common Format and MIME Type for Comma-Separated Values (CSV) Files. RFC 4180, IETF. <https://www.rfc-editor.org/rfc/rfc4180> — default CSV options.

Expected values in the tests: written by hand; no other program was run.

AI agents wrote version 0.3.0. Earlier versions are known only from the git history. The saved logs of that version show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/duckdb) holds the same list for programs.
