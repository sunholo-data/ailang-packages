# sunholo/bigquery — Agent Guide

Thin `Net` BigQuery REST v2 client built on `sunholo/http_helpers` and `sunholo/sql_builder` (`[effects] max = ["Net"]`).

## Import Paths

```ailang
import pkg/sunholo/bigquery/protocol (
  BqConfig, BqField, BqSchema, BqCell, BqNull, BqString, BqNested, BqRow,
  QueryParameter, QueryRequest, JobReference, QueryResponse,
  DatasetSummary, DatasetListResponse, TableInfo, BqError,
  defaultConfig, defaultQueryRequest, buildSqlQueryRequest,
  buildJobsQueryHttp, buildGetQueryResultsHttp, buildDatasetsListHttp, buildTablesGetHttp,
  decodeSchema, decodeRow, decodeQueryResponse, decodeDatasetListResponse, decodeTableInfo,
  formatBqError
)
import pkg/sunholo/bigquery/client (
  jobsQuery, querySelect, getQueryResults, listDatasets, getTable
)
```

## Notes

- `protocol.ail` is **100% pure (`! {}`)** and offline-testable.
- `buildSqlQueryRequest` renders `sql_builder/sql.SelectQuery` in Postgres `$n` mode and rewrites `$1..$n` placeholders outside single/double quotes into BigQuery Standard SQL `@p1..@pn` named parameters with `parameterMode: "NAMED"`.
- `decodeQueryResponse` decodes BigQuery's string-encoded `totalRows`, `schema.fields`, `rows[].f[].v`, and `jobReference`.
- Local path dependencies (`../http-helpers`, `../sql-builder`) follow the workspace unpublished-dep policy (`ailang lock`, `HOME=/tmp ailang pkg quality --no-run --strict .`, direct `ailang run --entry main _smoke.ail`).

## Validation

```sh
ailang lock
ailang check --package .
ailang check --strict-bytecode protocol.ail client.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --no-run --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Google BigQuery REST API v2 reference](https://cloud.google.com/bigquery/docs/reference/rest) | specification | endpoints, field names and row encoding | Google LLC | [CC-BY-4.0 (text)](https://developers.google.com/site-policies) |
| [google-cloud-bigquery](https://github.com/googleapis/python-bigquery) 3.47.2 | interface modelled on | Idea of query, dataset and table calls | Google LLC | [Apache-2.0](https://github.com/googleapis/python-bigquery/blob/main/LICENSE) |
| [bigrquery (R)](https://cran.r-project.org/package=bigrquery) 1.6.3 | general inspiration | Client scope in general | Hadley Wickham, Jennifer Bryan | [MIT](https://cran.r-project.org/package=bigrquery) |

Expected values in the tests: written by hand; no other program was run and no live service was called.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/bigquery) holds the same list for programs.
