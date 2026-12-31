# sunholo/sql_builder

Build parameterized SQL for PostgreSQL, SQLite and DuckDB. The package is pure and needs no capabilities.

For an app beside this checkout’s `packages/` directory, add this dependency to `ailang.toml` and run `ailang lock`.

```toml
[dependencies]
"sunholo/sql_builder" = { path = "../packages/sql-builder" }
```

```ailang
import pkg/sunholo/sql_builder/sql (Postgres, selectFrom, whereExpr, Eq, Col, Param, PInt, buildSelect)
import std/string (contains)

test "keep the customer ID in the parameter list" {
  let q = whereExpr(Eq(Col("id"), Param(PInt(42))), selectFrom("customers"));
  let stmt = buildSelect(Postgres, q);
  contains(stmt.sql, "$1") && stmt.params == [PInt(42)]
}
```

The `sql` module provides expressions, statement builders and dialect renderers. Pass the rendered SQL and its ordered parameters to your database driver together.

See [AGENT.md](AGENT.md) for details.
