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

## Credits & Inspiration

Client ergonomics inspired by Python `google-cloud-bigquery` and R `bigrquery`, targeting the Google BigQuery REST API v2.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
