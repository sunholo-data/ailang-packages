# sunholo/bigquery

Prepare queries and call the BigQuery REST API with a project ID and access token. The package effect ceiling is `Net`.

For an app beside this checkout’s `packages/` directory, add this dependency to `ailang.toml` and run `ailang lock`.

```toml
[dependencies]
"sunholo/bigquery" = { path = "../packages/bigquery" }
```

```ailang
import pkg/sunholo/bigquery/protocol (defaultQueryRequest)

test "use GoogleSQL by default" {
  let req = defaultQueryRequest("SELECT 42 AS answer");
  req.query == "SELECT 42 AS answer" && not req.useLegacySql
}
```

`protocol` builds requests and decodes responses. Use `client.jobsQuery` to submit a query and `getQueryResults` to retrieve results for an unfinished job.

See [AGENT.md](AGENT.md) for details.
