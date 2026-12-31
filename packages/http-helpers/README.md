# sunholo/http_helpers

Build HTTP requests with fluent options records, percent-encoded query strings,
auth headers, per-request timeouts, typed `HttpError` results, bounded
pagination, and JSON response parsing. Request/response builders are pure and
network execution helpers require `Net` (`[effects] max = ["Net"]`).

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/http_helpers" = { path = "../ailang-packages/packages/http-helpers" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/option (Some)
import pkg/sunholo/http_helpers/request (buildUrl, defaultRequest, withBearer, withQuery)
import pkg/sunholo/http_helpers/response (extractNextLink, isRetryable)

test "build a request URL and parse RFC 8288 pagination" {
  let req = withBearer(
    withQuery({ defaultRequest() | url: "https://api.example.com/items" }, "limit", "50"),
    "tok-123"
  );
  let link = [{ name: "Link", value: "<https://api.example.com/items?page=2>; rel=\"next\"" }];
  buildUrl(req.url, req.query) == "https://api.example.com/items?limit=50" &&
  extractNextLink(link) == Some("https://api.example.com/items?page=2") &&
  isRetryable(429)
}
```

Use `request` (`defaultRequest`, `withHeader`, `withBearer`, `withApiKey`,
`withQuery`, `withJsonBody`, `execute`, `fetchAllPages`, `fetchLinkPages`) to
build and send requests, and `response` (`parseJsonResponse`, `requireOkTyped`,
`requireField`, `isRetryableError`, `formatHttpError`) to handle responses.

See [AGENT.md](AGENT.md) for the full guide.
