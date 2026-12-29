# sunholo/sqlite_worker — Agent Guide

Thin D5 SQLite worker client built on `sunholo/worker_rpc` and `sunholo/sql_builder` (`[effects] max = ["Process"]`).

## Import Paths

```ailang
import pkg/sunholo/sqlite_worker/query (
  DbConfig, CellValue, CNull, CBool, CInt, CFloat, CText, Row, QueryResult, SqliteError,
  defaultConfig, readonlyConfig, inlineParams,
  buildSelectScript, buildInsertScript, buildUpdateScript, buildDeleteScript,
  wrapTransaction, buildArgs, stdinScript, encodeQueryRpc, encodeTxRpc,
  decodeJsonRows, decodeRpcRows, formatSqliteError,
  cellAsString, cellAsInt, cellAsFloat, cellAsBool, rowGet
)
import pkg/sunholo/sqlite_worker/client (
  execScript, querySelect, execInsert, execUpdate, execDelete, execTransaction
)
```

## Notes

- `query.ail` is **100% pure (`! {}`)** and offline-testable.
- **Values are quoted text, not bound parameters.** The `sqlite3` program can't bind a value from outside, so `inlineParams` writes each one into the SQL as a literal, outside `'...'` and `"..."`, with single quotes doubled. It rejects a wrong number of values.
- **A value is kept as it is or refused.** Text with a NUL and floats that are not finite are errors. `5.0` is stored as a float. `Lit` values, identifiers and `UnsafeRaw` text come from `sql_builder`, which removes NUL from them: use `Param` for data.
- `client.ail` runs `sqlite3 -bail -json`, honoring `cfg.timeoutMs`, `cfg.busyTimeoutMs`, and `cfg.readonly`. `sqlite3` reads the SQL from its standard input, so values are not in the list of programs that every user can see, and may be megabytes long. It gets `PATH`, `HOME` and `TMPDIR` from the environment, and no keys.
- **Needs `sh` and `env`, and for SQL over 100,000 bytes `mktemp`, `mkfifo`, `cat` and `rm`:** any POSIX system, not Windows. A `--process-allowlist` has to allow `sh` (and `rm`), and then no longer limits what is started.
- `execScript` stops at the first error; what was done before it stays, unless it is in a transaction. A line of the script that starts with a dot is SQL, not a command of `sqlite3`, except the first line: don't pass a script you don't trust.
- **Reading:** `sqlite3 -json` cuts text at a NUL that another program stored. Select `hex(column)` where that can happen.
- Each statement starts `sqlite3` anew (about 25 ms). Put many writes in one `execTransaction`.
- Local path dependencies (`../worker-rpc`, `../sql-builder`) follow the workspace unpublished-dep policy (`ailang lock`, `HOME=/tmp ailang pkg quality --no-run --strict .`, direct `ailang run --entry main _smoke.ail`).

## Validation

```sh
ailang lock
ailang check --package .
ailang check --strict-bytecode query.ail client.ail
ailang test --package .
ailang run --entry main _smoke.ail
ailang run --caps Process --entry main live_check.ail
HOME=/tmp ailang pkg quality --no-run --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [SQLite](https://sqlite.org/cli.html) | specification | options -json, -cmd, -bail and -readonly, how standard input is read, and the shape of JSON output | D. Richard Hipp and the SQLite developers | [public domain](https://sqlite.org/copyright.html) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | general inspiration | `?` parameters | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/sqlite-worker) holds the same list for programs.
