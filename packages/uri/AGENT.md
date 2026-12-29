# sunholo/uri

Pure RFC 3986 URL parser, formatter, normalizer, relative resolver, query builder, and RFC 6570 Level 1–3 URI template expander (`[effects] max = []`, zero external dependencies). Zero `Net` effect.

## Install & Import

```ailang
import pkg/sunholo/uri/uri (
  QueryParam, Uri, UriError, InvalidUri,
  parse, format, normalizeDotSegments, joinPath,
  resolveRelative, withQuery, withQueryParams,
  queryParams, removeQuery, withoutFragment, expandTemplate
)
```

## Public API

- `type QueryParam = { name: string, value: string }`
- `type Uri = { scheme: string, hasAuthority: bool, userinfo: string, host: string, port: string, path: string, query: Option[string], fragment: string }`
- `type UriError = InvalidUri(string)`
- `parse(raw: string) -> Result[Uri, UriError] ! {}` — refuses control characters, malformed `%XX`, and hosts with an encoded ASCII character.
- `format(u: Uri) -> string ! {}` — re-brackets IPv6 hosts, preserves scheme-relative URLs, and percent-encodes anything a component may not hold.
- `normalizeDotSegments(path: string) -> string ! {}` — RFC 3986 §5.2.4, except that `/..//x` gives `/.//x`, not `//x`, which would read as a host.
- `joinPath(base: string, seg: string) -> string ! {}`
- `resolveRelative(base: Uri, ref: string) -> Result[Uri, UriError] ! {}` — RFC 3986 §5.2.2 (the 5.4 examples, and Python `urllib.parse.urljoin` on 300 generated references).
- `queryParams(u: Uri) -> [QueryParam] ! {}` — the query as decoded pairs, in order.
- `withQuery(u: Uri, key: string, value: string) -> Uri ! {}`
- `withQueryParams(u: Uri, params: [QueryParam]) -> Uri ! {}`
- `removeQuery(u: Uri, key: string) -> Uri ! {}`
- `withoutFragment(u: Uri) -> Uri ! {}`

The three functions that change a query leave the other parameters exactly as written.
- `expandTemplate(tmpl: string, vars: Map[string, string]) -> string ! {}` — RFC 6570 Level 1–3 (`{var}`, `{+var}`, `{#var}`, `{.var}`, `{/var}`, `{;var}`, `{?var}`, `{&var}`).

## What is encoded and what is not

`userinfo`, `host`, `path`, `query` and `fragment` hold the text as written in the address, percent-encoded.
So `format(parse(s))` keeps a signed query valid. Exceptions: characters a URI may not hold are encoded, a `%` in a
query that starts no `%XX` becomes `%25`, and a `#` with nothing after it is dropped.

- **Reading the query:** `queryParams(u)` decodes it. Both `+` and `%20` are a space.
- **No query and an empty one:** `query` is `None` without `?` and `Some("")` for a bare `?`.

- **Reading a path as text:** split on `/` first, then decode each segment. `std/net.parseUrl` decodes:
  `parseUrl("/${segment}")` gives `/` and the decoded text in `path`. Treat the result as untrusted:
  it can hold `/`, `..`, line breaks or NUL.
- **Putting text into a path:** use `urlEncode` from `std/net` on each segment. `format` encodes `?`, `#`,
  spaces and control characters for you, but it cannot know that a `/` or `%41` was meant literally.
- **Encoded dots:** `%2e%2e` is never treated as `..` here. Browsers and some servers do treat it so.
- **Passwords:** `format` writes `userinfo` back. Use `{ u | userinfo: "" }` before logging or showing an address.
- **`hasAuthority`** is true when `//` was present. It tells `file:///x` from `file:/x`.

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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [yarl](https://github.com/aio-libs/yarl) 1.25.1 | general inspiration | immutable URL with withQuery/withoutFragment style builders | Andrew Svetlov and aio-libs team | [Apache-2.0](https://github.com/aio-libs/yarl/blob/v1.25.1/LICENSE) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | answers checked against | Relative references: eight in the tests, 300 generated | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Publications and standards:

- Berners-Lee, T., Fielding, R., Masinter, L. (2005). Uniform Resource Identifier (URI): Generic Syntax. RFC 3986 (STD 66), IETF. <https://doi.org/10.17487/RFC3986> — Component syntax (3, appendix B), reference resolution (5.2), recomposition (5.3).
- Gregorio, J., Fielding, R., Hadley, M., Nottingham, M., Orchard, D. (2012). URI Template. RFC 6570, IETF. <https://doi.org/10.17487/RFC6570> — Template operators for levels 1-3.

Expected values in the tests: Python 3.14.5 `urljoin` for eight relative references, and examples from RFC 3986 (1.1.2, 5.4) and RFC 6570.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/uri) holds the same list for programs.
