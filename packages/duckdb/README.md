# sunholo/duckdb

Query a local database with the DuckDB CLI or build SQL and decode rows in pure AILANG. The package effect ceiling is `IO`, `Process`, `FS`.

For an app beside this checkout’s `packages/` directory, add this dependency to `ailang.toml` and run `ailang lock`.

```toml
[dependencies]
"sunholo/duckdb" = { path = "../packages/duckdb" }
```

```ailang
import pkg/sunholo/duckdb/sql (quoteString)

test "quote a literal containing an apostrophe" {
  quoteString("O'Brien") == "'O''Brien'"
}
```

`types` defines database settings and values. `sql` builds CSV and Parquet statements and `decode` reads typed columns. The `query` and `schema` modules need `duckdb` on your path for execution.

See [AGENT.md](AGENT.md) for details.
