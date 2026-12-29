# Changelog

## 0.2.0

- **Security:** the whole statement, values included, was an argument of `sqlite3`, where every user of the machine could read it with `ps`. It now goes over standard input.
- **Security:** `sqlite3` got every environment variable of the calling program. It now gets `PATH`, `HOME` and `TMPDIR`.
- Long statements work: 1.1 MB failed on macOS, and 128 KB is the limit for one argument on Linux. 3 MB is checked.
- **Breaking:** text with a NUL character is an error. It was removed without a word, so another text was stored.
- A float without a fraction, such as `5.0`, is stored as a float. It was written as `5`, an integer.
- `NaN` and infinity are errors that say so.
- A script stops at its first error (`-bail`), as before.
- **Breaking:** `buildArgs` takes only the configuration. New: `stdinScript`.
- **Breaking:** needs a POSIX `sh`, and a `--process-allowlist` has to allow it.
- `AGENT.md` no longer calls the values parameters: they are quoted text. One statement takes about 25 ms instead of 12.
- The licence text and the list of sources (`[attribution]`) are in the package.
- `live_check.ail` checks with the real `sqlite3` what is stored and returned.
- Uses `sunholo/worker_rpc` 0.2.0. Needs AILANG 1.7.0.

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
