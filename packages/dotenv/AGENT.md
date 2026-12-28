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

## Credits & Inspiration

`.env` parsing and serialization are inspired by **python-dotenv**, and INI section-map parsing is inspired by **Python `configparser`** conventions.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
