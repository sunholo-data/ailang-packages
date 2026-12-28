# Changelog — sunholo/sql_builder

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- No behaviour change.

## 0.1.0

- feature: initial pure zero-dependency parameterized SQL AST and multi-dialect renderer (`sunholo/sql_builder/sql`).
- Dialects: `DuckDb` (`$1, $2`), `Postgres` (`$1, $2`), `Sqlite` (`?`).
- Expressions: `Col`, `QualifiedCol`, `Lit`, `Param`, `Eq`/`Neq`/`Lt`/`Lte`/`Gt`/`Gte`, `And`/`Or`/`Not`, `In`, `IsNull`/`IsNotNull`, `Like`, `Between`, `UnsafeRaw`.
- Queries: `SelectQuery` (`selectFrom`, `distinct`, `columns`, `whereExpr`, `andWhere`, `join`, `groupBy`, `having`, `orderBy`, `limit`, `offset`), `InsertQuery`, `UpdateQuery`, `DeleteQuery`, returning `BuiltSql = { sql, params }`.
- Safe quoting helpers: `escapeString`, `quoteString`, `quoteIdent`, `renderLiteral` (NUL stripping and quote doubling).
