# sunholo/sqlite_worker

Run SQL through the sqlite3 CLI and decode JSON rows. The package effect ceiling is `Process`.

For an app beside this checkout’s `packages/` directory, add this dependency to `ailang.toml` and run `ailang lock`.

```toml
[dependencies]
"sunholo/sqlite_worker" = { path = "../packages/sqlite-worker" }
```

```ailang
import pkg/sunholo/sqlite_worker/query (readonlyConfig, buildArgs)

test "open an existing file for reading" {
  let cfg = readonlyConfig("catalog.db");
  buildArgs(cfg) == ["-bail", "-json", "-cmd", ".timeout 5000", "-readonly", "catalog.db"]
}
```

`query` builds commands, renders SQL and handles worker messages. `client` runs scripts and transactions with `sqlite3` on your path. It passes SQL through standard input.

See [AGENT.md](AGENT.md) for details.
