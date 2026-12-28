# sunholo/sqlite_worker — Agent Guide

Thin D5 SQLite worker client built on `sunholo/worker_rpc` and `sunholo/sql_builder` (`[effects] max = ["Process"]`).

## Import Paths

```ailang
import pkg/sunholo/sqlite_worker/query (
  DbConfig, CellValue, CNull, CBool, CInt, CFloat, CText, Row, QueryResult, SqliteError,
  defaultConfig, readonlyConfig, inlineParams,
  buildSelectScript, buildInsertScript, buildUpdateScript, buildDeleteScript,
  wrapTransaction, buildArgs, encodeQueryRpc, encodeTxRpc,
  decodeJsonRows, decodeRpcRows, formatSqliteError,
  cellAsString, cellAsInt, cellAsFloat, cellAsBool, rowGet
)
import pkg/sunholo/sqlite_worker/client (
  execScript, querySelect, execInsert, execUpdate, execDelete, execTransaction
)
```

## Notes

- `query.ail` is **100% pure (`! {}`)** and offline-testable.
- `inlineParams` substitutes SQLite `?` placeholders strictly outside `'...'` and `"..."` literals using `sql_builder/sql.renderLiteral` (NUL bytes stripped, single quotes doubled) and rejects parameter-count mismatches.
- `client.ail` executes `sqlite3 -json` via `std/process.execWith` honoring `cfg.timeoutMs`, `cfg.busyTimeoutMs`, and `cfg.readonly`.
- Local path dependencies (`../worker-rpc`, `../sql-builder`) follow the workspace unpublished-dep policy (`ailang lock`, `HOME=/tmp ailang pkg quality --no-run --strict .`, direct `ailang run --entry main _smoke.ail`).

## Validation

```sh
ailang lock
ailang check --package .
ailang check --strict-bytecode query.ail client.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --no-run --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [SQLite](https://sqlite.org/cli.html) | specification | options -json, -cmd and -readonly and the shape of JSON output | D. Richard Hipp and the SQLite developers | [public domain](https://sqlite.org/copyright.html) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | general inspiration | `?` parameters | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/sqlite-worker) holds the same list for programs.
