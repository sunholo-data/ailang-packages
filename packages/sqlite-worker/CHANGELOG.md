# Changelog

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Uses `sunholo/worker_rpc` 0.1.1, `sunholo/sql_builder` 0.1.1.
- No behaviour change.

## 0.1.0

- Initial Layer 4 release built on `sunholo/worker_rpc` and `sunholo/sql_builder` (`[effects] max = ["Process"]`).
- `sunholo/sqlite_worker/query`: pure SQLite JSON-mode config/args builders, quote-aware `?` parameter rendering (`inlineParams`), `SelectQuery`/`InsertQuery`/`UpdateQuery`/`DeleteQuery` script builders, `wrapTransaction`, `worker_rpc` NDJSON request/response helpers (`encodeQueryRpc`, `encodeTxRpc`, `decodeRpcRows`), typed `CellValue`/`Row`/`QueryResult` decoders, and cell accessors.
- `sunholo/sqlite_worker/client`: thin `std/process.execWith` adapter (`execScript`, `querySelect`, `execInsert`, `execUpdate`, `execDelete`, `execTransaction`).
- Pure offline unit tests and smoke check requiring no live `sqlite3` binary.
