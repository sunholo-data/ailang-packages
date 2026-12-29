# sunholo/dotenv

Pure `.env` and INI parser & serializer. Zero external package dependencies and zero effects (`[effects] max = []`).

## Modules

- `sunholo/dotenv/dotenv` — `.env` parsing and canonical serialization.
- `sunholo/dotenv/ini` — INI section-map parsing.

## Import Paths & Signatures

### `sunholo/dotenv/dotenv`

```ailang
import pkg/sunholo/dotenv/dotenv (
  DotenvError, formatError, parseDotenv, parseDotenvMap, formatDotenv
)
```

| Symbol | Signature | Notes |
|--------|-----------|-------|
| `DotenvError` | `{ line: int, message: string } deriving (Eq)` | 1-based line number |
| `formatError` | `(DotenvError) -> string` | `"line N: message"` |
| `parseDotenv` | `(string) -> Result[[(string, string)], DotenvError]` | Preserves order; supports `export`, `#` comments, `'...'`, `"..."` escapes |
| `parseDotenvMap` | `(string) -> Result[Map[string, string], DotenvError]` | Last duplicate key wins |

### Key rules (`.env`)

A key must be non-empty and contain only letters, digits, `_`, `.` and `-`.
A key **must not start with a digit**: `1A=2` is `Err` (line 1, `invalid key '1A'`),
while `_1A=2`, `A1=2`, `.x=2` and `-z=2` parse fine. This matches `sunholo/config`,
so the two packages agree on every `.env` line.

## Choosing between `sunholo/dotenv` and `sunholo/config`

Both packages parse `.env` text and both export a `parseDotenvMap`; they agree on
the dialect (comments, `export`, quotes, escapes, inline comments) **and** on the
key rule above. Pick by error shape and scope:

- Use **`sunholo/dotenv`** when you want structured errors and/or ordered output:
  `parseDotenv` preserves source order as `[(string, string)]` and every failure is
  a `DotenvError { line, message }` you can pattern-match, format with
  `formatError`, or compare (it derives `Eq`). Also use it for `formatDotenv`
  round-tripping and for INI files (`parseIni`), which config does not provide.
- Use **`sunholo/config`** when you want plain `string` errors (or its broader
  configuration loading beyond `.env` text) and do not need ordering or the INI
  parser.
| `formatDotenv` | `([(string, string)]) -> string` | Quotes values containing spaces, `#`, quotes, backslashes, or control escapes |

### `sunholo/dotenv/ini`

```ailang
import pkg/sunholo/dotenv/ini (parseIni)
```

| Symbol | Signature | Notes |
|--------|-----------|-------|
| `parseIni` | `(string) -> Result[Map[string, Map[string, string]], DotenvError]` | Supports `#`/`;` comments, `[section]`, `=`/`:`; top-level keys stored under `""` |

## Validation

```bash
ailang check --package .
ailang check --strict-bytecode dotenv.ail
ailang check --strict-bytecode ini.ail
ailang test --package .
ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [python-dotenv](https://github.com/theskumar/python-dotenv) 1.2.5 | interface modelled on | the .env dialect: export prefix, quotes, inline comments after whitespace | Saurabh Kumar and contributors | [BSD-3-Clause](https://github.com/theskumar/python-dotenv/blob/v1.2.5/LICENSE) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | interface modelled on | the INI dialect: # and ; comments, = or : separators | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/dotenv) holds the same list for programs.
