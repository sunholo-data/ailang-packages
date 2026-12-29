# sunholo/http_helpers

## When to use this package
Use when making HTTP API calls from AILANG. Provides fluent request options records (`{ defaultRequest() | ... }`), percent-encoded query string building, Bearer/API-key auth headers, all 6 `std/net` HTTP methods (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `HEAD`), per-request timeouts via `std/net.httpRequestWith`, typed `HttpError` ADTs, status classifiers, bounded pagination, and JSON response parsing.

Requires AILANG >= 1.1.0 (for `std/net.httpRequestWith`). Ceiling: `[effects] max = ["Net"]`.

## Quick start
```ailang
import pkg/sunholo/http_helpers/request (
  defaultRequest, withBearer, withQuery, withJsonBody, execute, fetchLinkPages
)
import pkg/sunholo/http_helpers/response (
  parseJsonResponse, requireField, isRetryableError, formatHttpError
)

let req = withBearer(
  withQuery({ defaultRequest() | url: "https://api.example.com/items", timeoutMs: 10000 }, "limit", "50"),
  token
)

match execute(req) {
  Ok(resp) => match parseJsonResponse(resp) {
    Ok(json) => requireField(json, "name"),
    Err(err) => Err(formatHttpError(err))
  },
  Err(err) => Err(formatHttpError(err))
}
```

## Exported types

- `request.Header = { name: string, value: string }`
- `request.HttpRequestOptions = { method: string, url: string, headers: [Header], query: [Header], body: string, timeoutMs: int }`
- `response.HttpError = HttpStatus(int, string) | HttpNetwork(string) | HttpParseError(string) | HttpInvalidRequest(string)`

## Exported functions

### `sunholo/http_helpers/request`

| Function | Signature | Description |
|----------|-----------|-------------|
| `defaultRequest` | `() -> HttpRequestOptions` | Default GET request with 30000 ms timeout |
| `bearerHeaders` | `string -> [Header]` | `Authorization: Bearer` + JSON Content-Type |
| `jsonHeaders` | `() -> [Header]` | JSON Content-Type header |
| `apiKeyHeaders` | `string -> [Header]` | `x-api-key` + JSON Content-Type |
| `withHeader` | `(HttpRequestOptions, string, string) -> HttpRequestOptions` | Set/replace a header |
| `withBearer` | `(HttpRequestOptions, string) -> HttpRequestOptions` | Set Bearer + JSON headers |
| `withApiKey` | `(HttpRequestOptions, string) -> HttpRequestOptions` | Set API key + JSON headers |
| `withQuery` | `(HttpRequestOptions, string, string) -> HttpRequestOptions` | Set/replace a query parameter |
| `withJsonBody` | `(HttpRequestOptions, Json) -> HttpRequestOptions` | Encode JSON body and set Content-Type |
| `buildQueryString` | `[Header] -> string` | Percent-encoded query string (`std/net.urlEncode`) |
| `buildUrl` | `(string, [Header]) -> string` | Append query params preserving existing `?`/`&` |
| `mergeQueryParams` | `([Header], [Header]) -> [Header]` | Merge query param lists (overrides win) |
| `isSupportedMethod` | `string -> bool` | True for `GET`/`POST`/`PUT`/`PATCH`/`DELETE`/`HEAD` |
| `execute` | `HttpRequestOptions -> Result[HttpResponse, HttpError] ! {Net}` | Execute request with `httpRequestWith` timeout |
| `executeWith` | `(method, url, headers, body, timeoutMs) -> Result[HttpResponse, HttpError] ! {Net}` | Direct `httpRequestWith` wrapper |
| `authGet` / `authDelete` / `authHead` | `(url, token) -> Result[HttpResponse, string] ! {Net}` | Backward-compatible Bearer auth helpers |
| `authPost` / `authPut` / `authPatch` | `(url, token, body) -> Result[HttpResponse, string] ! {Net}` | Backward-compatible Bearer auth helpers with body |
| `authPostJson` | `(url, token, Json) -> Result[HttpResponse, string] ! {Net}` | POST encoded JSON with Bearer auth |
| `fetchAllPages` | `(HttpRequestOptions, maxPages, nextUrl) -> Result[[HttpResponse], HttpError] ! {Net}` | Bounded pagination via custom cursor extractor |
| `fetchLinkPages` | `(HttpRequestOptions, maxPages) -> Result[[HttpResponse], HttpError] ! {Net}` | Bounded pagination via RFC 8288 `Link` header |

### `sunholo/http_helpers/response`

| Function | Signature | Description |
|----------|-----------|-------------|
| `isSuccess` | `int -> bool` | True for 200..299 |
| `isRedirect` | `int -> bool` | True for 300..399 |
| `isClientError` | `int -> bool` | True for 400..499 |
| `isServerError` | `int -> bool` | True for 500..599 |
| `isRetryable` | `int -> bool` | True for 408, 429, and 5xx |
| `isRetryableError` | `HttpError -> bool` | True for a retryable `HttpStatus` and for `HttpNetwork`, unless `isRefused` |
| `isRefused` | `string -> bool` | True when the message of `HttpNetwork` says that `std/net` refused the request (blocked address, host, scheme or header, bad URL, answer too large) |
| `formatHttpError` | `HttpError -> string` | Human-readable error message |
| `requireOk` | `HttpResponse -> Result[string, string]` | Check `resp.ok`, return body or string error |
| `requireOkTyped` | `HttpResponse -> Result[string, HttpError]` | Check 2xx, return body or `HttpStatus` |
| `parseJsonBody` | `string -> Result[Json, string]` | Parse JSON string |
| `parseJsonResponse` | `HttpResponse -> Result[Json, HttpError]` | Require 2xx and parse JSON |
| `requireField` | `(Json, string) -> Result[string, string]` | Extract required string field |
| `extractNextLink` | `[Header] -> Option[string]` | Parse RFC 8288 `Link: <url>; rel="next"` |

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [httr2 (R)](https://cran.r-project.org/package=httr2) 1.3.0 | general inspiration | Building a request step by step from an options value | Hadley Wickham, Maximilian Girlich | [MIT](https://cran.r-project.org/package=httr2) |
| [Requests](https://github.com/psf/requests) 2.34.2 | general inspiration | General request/response helper vocabulary | Kenneth Reitz and contributors | [Apache-2.0](https://github.com/psf/requests/blob/v2.34.2/LICENSE) |
| [HTTPX](https://github.com/encode/httpx) 0.29.0 | general inspiration | Separating network errors from status errors | Tom Christie; Encode OSS Ltd | [BSD-3-Clause](https://github.com/encode/httpx/blob/0.29.0/LICENSE.md) |

Publications and standards:

- Nottingham, M. (2017). Web Linking. RFC 8288, IETF. <https://www.rfc-editor.org/rfc/rfc8288> — Link header with rel=next.
- Jones, M. & Hardt, D. (2012). The OAuth 2.0 Authorization Framework: Bearer Token Usage. RFC 6750, IETF. <https://www.rfc-editor.org/rfc/rfc6750> — Authorization: Bearer header.
- Fielding, R., Nottingham, M. & Reschke, J. (eds.) (2022). HTTP Semantics. RFC 9110, IETF. <https://www.rfc-editor.org/rfc/rfc9110> — Status code classes.

Expected values in the tests: written by hand; no other program was run.

AI agents wrote version 0.2.0. Earlier versions are known only from the git history. The saved logs of that version show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/http-helpers) holds the same list for programs.
