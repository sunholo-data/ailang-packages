# Changelog — sunholo/duckdb

## 0.4.0

Security fix. SQL can read the environment of the `duckdb` program with `getenv`, and that program was given every variable this
program had, keys and passwords included.

- **Breaking:** `duckdb` now gets only the base variables (`PATH`, `HOME`, the language and so on: `baseNames()` in `sunholo/worker_rpc/env`).
- **Breaking:** `DB` has a field `env`. `openDB(path)` fills it in; a record written by hand needs it.
- New: `openDBWith(path, env)`, for SQL that needs more, such as `baseAnd(["motherduck_token"])`, or `InheritAll` for everything.
- The program is started through `sh`, so `--process-allowlist` must name `sh` in place of `duckdb`.
- Needs AILANG 1.7.0, for `sunholo/worker_rpc`.

## 0.3.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- No behaviour change.

## 0.3.0

- feature: add pure `sunholo/duckdb/sql` module with safe SQL escaping (`escapeSqlString`, `quoteString`, `quoteIdent`, `formatLiteral`), options records (`CsvOptions`, `defaultCsvOptions`, `ParquetOptions`, `defaultParquetOptions`), and CSV/Parquet SQL builders (`buildCopyToCsvSql`, `buildCopyFromCsvSql`, `buildReadCsvSql`, `buildCreateTableFromCsvSql`, `buildCopyToParquetSql`, `buildReadParquetSql`, `buildCreateTableFromParquetSql`).
- feature: add pure `sunholo/duckdb/decode` module with typed row decoding helpers (`rowString`, `rowInt`, `rowFloat`, `rowBool`, plus optional `*Opt` variants and `formatDecodeError`) returning structured `Result[_, DecodeError]`.
- feature: add `SqlLiteral` and `DecodeError` ADTs to `sunholo/duckdb/types`.
- feature: add `exportCsv`, `importCsv`, `exportParquet`, and `importParquet` wrappers in `sunholo/duckdb/schema`, and route `tableExists`, `limitsPrelude`, and `tryStrptimeChain` string literals through `quoteString`.
- quality: add contracts on all exported functions, pure unit tests (`sql_test.ail`, `decode_test.ail`) that run without a live `duckdb` CLI, and offline `_smoke.ail`.

## 0.2.1

Fixes 0.2.0, which made writes read-only too.

`schema.execScript` was implemented by calling `query`, so the read/write
split was a naming convention rather than a fact. Turning `query` read-only
therefore turned every write read-only as well, and a fresh database could not
be created at all: `eparse index` failed with "Cannot open database ... in
read-only mode: database does not exist". The write path is now its own
invocation (`query.execRaw`), and both share one process wrapper so the split
cannot quietly collapse again.

0.2.0 was never depended on by a published package, so nothing was broken in
the field.

## 0.2.0

Reads open the database **read-only**.

DuckDB allows either many readers or one writer. `query` (and so `queryAll`,
`queryOne`, `scalar`) opened read-write for a SELECT, which took the exclusive
lock — so two simultaneous reads of the same database collided. Measured
26 Sept 2026 against an 83,825-message archive: **3 of 4 concurrent
`eparse query` calls failed** with `Conflicting lock is held`, and DuckDB's own
error text names `-readonly` as the fix. Anything serving reads concurrently —
an MCP server, several shells, a scheduled job alongside a person — hit this.

Two behaviour changes follow, both deliberate:

- **A write sent through the read half is refused** by DuckDB rather than
  performed. Writes belong in `schema.execScript`, which still opens
  read-write. Nothing in `sunholo/email` wrote through `query*`.
- **Querying a path that does not exist is an error** (`Cannot open database
  ... in read-only mode: database does not exist`) instead of silently
  CREATING an empty database and returning no rows. A caller that meant to
  create one wants `execScript`; a caller with a typo wants the error.

`":memory:"` keeps the read-write form: DuckDB refuses to launch an in-memory
database read-only, and it has no second process to race.

No signature changed, and no new effect — the decision is made from the path
string, so the package's effect ceiling is untouched. That matters because
`sunholo/email` deliberately carries no `FS` in its ceiling, and an existence
check here would have forced one on it.
