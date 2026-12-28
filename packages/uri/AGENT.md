# sunholo/uri

Pure RFC 3986 URL parser, formatter, normalizer, relative resolver, query builder, and RFC 6570 Level 1–3 URI template expander (`[effects] max = []`, zero external dependencies). Built over pure `std/net` helpers with zero `Net` effect.

## Install & Import

```ailang
import pkg/sunholo/uri/uri (
  QueryParam, Uri, UriError, InvalidUri,
  parse, format, normalizeDotSegments, joinPath,
  resolveRelative, withQuery, withQueryParams,
  removeQuery, withoutFragment, expandTemplate
)
```

## Public API

- `type QueryParam = { name: string, value: string }`
- `type Uri = { scheme: string, host: string, port: string, path: string, query: [QueryParam], fragment: string }`
- `type UriError = InvalidUri(string)`
- `parse(raw: string) -> Result[Uri, UriError] ! {}`
- `format(u: Uri) -> string ! {}` — re-brackets IPv6 hosts and preserves scheme-relative URLs.
- `normalizeDotSegments(path: string) -> string ! {}` — RFC 3986 §5.2.4.
- `joinPath(base: string, seg: string) -> string ! {}`
- `resolveRelative(base: Uri, ref: string) -> Result[Uri, UriError] ! {}` — RFC 3986 §5.2.2 (matches Python `urllib.parse.urljoin`).
- `withQuery(u: Uri, key: string, value: string) -> Uri ! {}`
- `withQueryParams(u: Uri, params: [QueryParam]) -> Uri ! {}`
- `removeQuery(u: Uri, key: string) -> Uri ! {}`
- `withoutFragment(u: Uri) -> Uri ! {}`
- `expandTemplate(tmpl: string, vars: Map[string, string]) -> string ! {}` — RFC 6570 Level 1–3 (`{var}`, `{+var}`, `{#var}`, `{.var}`, `{/var}`, `{;var}`, `{?var}`, `{&var}`).

## Effects & Limitations

- `[effects] max = []` — 100% pure, deterministic, zero `Net` capability.
- `expandTemplate` covers RFC 6570 Levels 1–3 (string variables); Level 4 prefix (`:n`) and explode (`*`) modifiers are not implemented.

## Validation

```bash
cd packages/uri
ailang lock
ailang check --package .
ailang check --strict-bytecode uri.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits & Inspiration

URI parsing, normalization, relative resolution, and template expansion follow **RFC 3986** (including §5.2.2 and §5.2.4) and **RFC 6570** (Level 1–3 URI Templates), inspired by **Python `urllib.parse`**, **yarl**, and **R urltools**.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
