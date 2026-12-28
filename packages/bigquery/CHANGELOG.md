# Changelog

## 0.1.0

- Initial Layer 4 release built on `sunholo/http_helpers` and `sunholo/sql_builder` (`[effects] max = ["Net"]`).
- `sunholo/bigquery/protocol`: pure BigQuery REST v2 request builders (`buildJobsQueryHttp`, `buildGetQueryResultsHttp`, `buildDatasetsListHttp`, `buildTablesGetHttp`), `sql_builder` `$n` → `@pn` Standard SQL parameter rewriting (`buildSqlQueryRequest`), and typed `TableSchema`/`TableRow`/`QueryResponse`/`DatasetListResponse`/`TableInfo` JSON decoders.
- `sunholo/bigquery/client`: thin `Net` client (`jobsQuery`, `querySelect`, `getQueryResults`, `listDatasets`, `getTable`).
- Pure offline unit tests and smoke check requiring no live GCP credentials or network access.
