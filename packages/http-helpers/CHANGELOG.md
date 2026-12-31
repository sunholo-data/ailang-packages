# sunholo/http_helpers

## 0.3.1

- Fixed: `isRefused` is true for a redirect whose `Location` is malformed, so `isRetryableError` no longer asks to repeat that request.

## 0.3.0

- **Behaviour change:** `isRetryableError` is false when `std/net` refused the request: a blocked address, host, scheme or header, a bad URL, or an answer that was too large. It was true, so callers repeated requests that could never succeed.
- New `isRefused` tells the two kinds of `HttpNetwork` apart. It reads the message, because `std/net` reports blocked addresses as `Transport`.
- The licence text and the list of sources (`[attribution]`) are in the package.

## 0.2.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- No behaviour change.

## 0.2.0

- feature: add fluent `HttpRequestOptions` record and `defaultRequest()` (`{ defaultRequest() | method: "PUT", timeoutMs: 5000 }`) plus `withHeader`, `withBearer`, `withApiKey`, `withQuery`, `withJsonBody`.
- feature: add percent-encoded query helpers (`buildQueryString`, `buildUrl`, `mergeQueryParams`) using `std/net.urlEncode`.
- feature: add `execute` and `executeWith` backed by `std/net.httpRequestWith` (supporting `GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `HEAD` and per-request `timeoutMs`), plus `authPut`, `authPatch`, `authDelete`, `authHead`.
- feature: add typed `HttpError` ADT (`HttpStatus`, `HttpNetwork`, `HttpParseError`, `HttpInvalidRequest`), status classifiers (`isSuccess`, `isRedirect`, `isClientError`, `isServerError`, `isRetryable`, `isRetryableError`), `formatHttpError`, `requireOkTyped`, `parseJsonResponse`, and RFC 8288 `extractNextLink`.
- feature: add bounded pagination helpers (`fetchAllPages`, `fetchLinkPages`).
- fix: align `response.requireOk` parameter type with `std/net.HttpResponse` (includes `bodyBytes: bytes`).
- quality: add contracts on all exported functions, native tests (`request_test.ail`, `response_test.ail`), and offline `_smoke.ail`.

## 0.1.5

- fix: align `authGet`/`authPost`/`authPostJson` return type annotations with the
  current `std/net.HttpResponse` record (it gained a `bodyBytes` field), so the
  package compiles again on ailang v0.39.5+. Exported signatures are otherwise
  unchanged for consumers.
