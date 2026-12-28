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

- **Types:** `Dialect` (`DuckDb | Sqlite | Postgres`), `SqlParam` (`PNull | PBool | PInt | PFloat | PText`), `Expr`, `JoinKind`, `JoinClause`, `SortDir`, `OrderClause`, `SelectQuery`, `InsertQuery`, `UpdateQuery`, `DeleteQuery`, `BuiltSql`
- **Quoting:** `escapeString`, `quoteString`, `quoteIdent`, `renderLiteral`
- **SELECT builders:** `selectFrom`, `distinct`, `columns`, `whereExpr`, `andWhere`, `join`, `groupBy`, `having`, `orderBy`, `limit`, `offset`
- **DML builders:** `insertInto`, `updateTable`, `updateWhere`, `deleteFrom`, `deleteWhere`
- **Renderers:** `countExprParams`, `buildSelect`, `buildInsert`, `buildUpdate`, `buildDelete`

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

## Credits & Inspiration

Parameterized SQL AST construction and multi-dialect rendering are inspired by **SQLAlchemy Core (`sqlalchemy.sql`)**, **PyPika**, and **R `DBI::sqlInterpolate`**, targeting **DuckDB**, **SQLite**, and **PostgreSQL** placeholder and quoting conventions.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
