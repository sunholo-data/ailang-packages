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
- `resolveRelative(base: Uri, ref: string) -> Result[Uri, UriError] ! {}` — RFC 3986 §5.2.2 (compared with Python `urllib.parse.urljoin` on eight references; queries are decoded and re-encoded, so results can differ).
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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [yarl](https://github.com/aio-libs/yarl) 1.25.1 | general inspiration | immutable URL with withQuery/withoutFragment style builders | Andrew Svetlov and aio-libs team | [Apache-2.0](https://github.com/aio-libs/yarl/blob/v1.25.1/LICENSE) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | answers checked against | Eight relative references | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Publications and standards:

- Berners-Lee, T., Fielding, R., Masinter, L. (2005). Uniform Resource Identifier (URI): Generic Syntax. RFC 3986 (STD 66), IETF. <https://doi.org/10.17487/RFC3986> — Reference resolution (5.2.2) and dot-segment removal (5.2.4).
- Gregorio, J., Fielding, R., Hadley, M., Nottingham, M., Orchard, D. (2012). URI Template. RFC 6570, IETF. <https://doi.org/10.17487/RFC6570> — Template operators for levels 1-3.

Expected values in the tests: Python 3.14.5 `urljoin` for eight relative references, and examples from RFC 3986 and RFC 6570.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/uri) holds the same list for programs.
