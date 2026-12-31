# sunholo/sql_builder

Pure zero-dependency parameterized SQL AST and safe multi-dialect renderer (`! {}`) for DuckDB, SQLite, and Postgres.

## Quick start

```ailang
import pkg/sunholo/sql_builder/sql (
  Postgres, Sqlite, PInt, PText, Col, Eq, Gte, Param, Desc,
  selectFrom, columns, whereExpr, andWhere, orderBy, limit, buildSelect
)

let q = limit(25, orderBy(Col("created_at"), Desc,
  andWhere(Gte(Col("age"), Param(PInt(18))),
    whereExpr(Eq(Col("status"), Param(PText("active"))),
      columns([Col("id"), Col("name")], selectFrom("users"))))))

let built = buildSelect(Postgres, q)
-- built.sql:    SELECT "id", "name" FROM "users" WHERE (("status" = $1) AND ("age" >= $2)) ORDER BY "created_at" DESC LIMIT 25
-- built.params: [PText("active"), PInt(18)]
```

## Exported API (`sunholo/sql_builder/sql`)

- **Types:** `Dialect` (`DuckDb | Sqlite | Postgres`), `SqlParam` (`PNull | PBool | PInt | PFloat | PText`), `Expr`, `Aggregate`, `JoinKind`, `JoinClause`, `SortDir`, `OrderClause`, `SelectQuery`, `InsertQuery`, `UpdateQuery`, `DeleteQuery`, `BuiltSql`
- **Quoting:** `escapeString`, `quoteString`, `quoteIdent`, `renderLiteral`
- **SELECT builders:** `selectFrom`, `distinct`, `columns`, `whereExpr`, `andWhere`, `join`, `groupBy`, `having`, `orderBy`, `limit`, `offset`
- **DML builders:** `insertInto`, `updateTable`, `updateWhere`, `deleteFrom`, `deleteWhere`
- **Renderers:** `countExprParams`, `buildSelect`, `buildInsert`, `buildUpdate`, `buildDelete`

## Aggregates

`Agg(function, expr)` with `AggCount`, `AggCountDistinct`, `AggSum`, `AggAvg`, `AggMin` or `AggMax`. `Named(expr, name)`
names a result column; use it in `columns` only. The newest entry of every page seen more than once:

```ailang
having(Gt(Agg(AggCount, Col("*")), Param(PInt(1))),
  groupBy([Col("page")],
    columns([Col("page"), Named(Agg(AggMax, Col("slot")), "last")], selectFrom("history"))))
-- SELECT "page", MAX("slot") AS "last" FROM "history" GROUP BY "page" HAVING (COUNT(*) > $1)
```

`COUNT(*)` is `Agg(AggCount, Col("*"))`. The other functions take a column, not `*`.

## Safety notes

- Bound values use `Param(...)` and emit `$1, $2` (Postgres/DuckDB) or `?` (SQLite) — never interpolated into SQL text.
- `In(expr, [])` renders `(1 = 0)` so empty filters produce valid SQL.
- `quoteIdent` and `quoteString` strip NUL bytes and double embedded quotes.
- `UnsafeRaw(rawSql)` is an explicit escape hatch; it strips NUL bytes but does not parse or sanitize SQL.

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode sql.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [SQLAlchemy](https://github.com/sqlalchemy/sqlalchemy) 2.1.10 | interface modelled on | Composable select, where, join and bound parameters | Mike Bayer; SQLAlchemy authors and contributors | [MIT](https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_1_10/LICENSE) |
| [PyPika](https://github.com/kayak/pypika) 0.51.1 | interface modelled on | Query-builder vocabulary | Timothy Heys; Kayak Germany, GmbH | [Apache-2.0](https://github.com/kayak/pypika/blob/v0.51.1/LICENSE.txt) |

Expected values in the tests: written by hand; the aggregate queries were also run in SQLite and DuckDB.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/sql-builder) holds the same list for programs.
