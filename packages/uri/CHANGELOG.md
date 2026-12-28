# Changelog — sunholo/uri

## 0.1.0

Initial pure Layer 1 release of `sunholo/uri`:

- `Uri` record and `UriError` ADT built over pure `std/net` (`parseUrl`, `parseQuery`, `urlEncode`).
- `parse`, `format` (including IPv6 bracket handling and scheme-relative URLs).
- RFC 3986 §5.2.4 `normalizeDotSegments`, `joinPath`, and §5.2.2 `resolveRelative` matching Python `urllib.parse.urljoin`.
- Order-preserving query builders: `withQuery`, `withQueryParams`, `removeQuery`, `withoutFragment`.
- RFC 6570 Level 1–3 URI template expander `expandTemplate` (`{var}`, `{+var}`, `{#var}`, `{.var}`, `{/var}`, `{;var}`, `{?var}`, `{&var}`, multi-variable lists, omitted undefined vars).
- Frozen Python `urllib.parse` and RFC 6570 specification oracle tests plus property tests.
