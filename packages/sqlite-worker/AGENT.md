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

## Credits & Inspiration

Query and transaction helpers inspired by Python `sqlite3` and R `RSQLite`, layered over the SQLite CLI JSON-mode protocol and `sunholo/worker_rpc`.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
