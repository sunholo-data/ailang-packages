# sunholo/config

## When to use this package
Validated configuration loading from environment variables (`[effects] max = ["Env"]`), plus a 100% pure parsing/validation module (`sunholo/config/parse`, `! {}`) with typed value parsers, multi-error collection, and pure `.env` text parsing (no `FS` effect required).

## Quick start
```ailang
import pkg/sunholo/config/loader (
  requireEnv, optionalEnv, requireAll, requireAllErrors,
  requireInt, optionalInt, requireFloat, optionalFloat,
  requireBool, optionalBool, requireEnum, requireCsvList,
  validateAll, parseDotenv, parseDotenvMap
)

let host = optionalEnv("HOST", "0.0.0.0")
let port = optionalInt("PORT", 8080)          -- Result[int, string] ! {Env}
let debug = optionalBool("DEBUG", false)      -- Result[bool, string] ! {Env}
let env = requireEnum("APP_ENV", ["dev", "staging", "prod"])
let origins = requireCsvList("CORS_ORIGINS")

-- Collect ALL missing env vars instead of failing on the first:
let batch = requireAllErrors(["DATABASE_URL", "API_KEY", "SECRET"])

-- Pure .env parsing (no FS capability required):
let pairs = parseDotenv("PORT=8080 # server\nDEBUG=true\n")
```

## Exported functions

### `sunholo/config/loader` (`! {Env}` adapters + pure convenience re-exports)
| Function | Signature | Effects |
|----------|-----------|---------|
| `requireEnv` | `(string) -> Result[string, string]` | `Env` |
| `optionalEnv` | `(string, string) -> string` | `Env` |
| `requireAll` | `([string]) -> Result[[string], string]` | `Env` |
| `requireAllErrors` | `([string]) -> Result[[string], [string]]` | `Env` |
| `requireInt` | `(string) -> Result[int, string]` | `Env` |
| `optionalInt` | `(string, int) -> Result[int, string]` | `Env` |
| `requireFloat` | `(string) -> Result[float, string]` | `Env` |
| `optionalFloat` | `(string, float) -> Result[float, string]` | `Env` |
| `requireBool` | `(string) -> Result[bool, string]` | `Env` |
| `optionalBool` | `(string, bool) -> Result[bool, string]` | `Env` |
| `requireEnum` | `(string, [string]) -> Result[string, string]` | `Env` |
| `requireCsvList` | `(string) -> Result[[string], string]` | `Env` |
| `validateAll` | `([Result[string, string]]) -> Result[[string], [string]]` | Pure |
| `parseDotenv` | `(string) -> Result[[(string, string)], string]` | Pure |
| `parseDotenvMap` | `(string) -> Result[Map[string, string], string]` | Pure |

### `sunholo/config/parse` (100% pure `! {}`)
| Function | Signature |
|----------|-----------|
| `parseIntValue` | `(string, string) -> Result[int, string]` |
| `parseFloatValue` | `(string, string) -> Result[float, string]` |
| `parseBoolValue` | `(string, string) -> Result[bool, string]` |
| `parseEnumValue` | `(string, string, [string]) -> Result[string, string]` |
| `parseCsvListValue` | `(string) -> [string]` |
| `validateAll` | `([Result[string, string]]) -> Result[[string], [string]]` |
| `parseDotenv` | `(string) -> Result[[(string, string)], string]` |
| `parseDotenvMap` | `(string) -> Result[Map[string, string], string]` |

## Semantics
- `optionalInt`, `optionalFloat`, and `optionalBool` return `Ok(defaultValue)` only when the variable is unset or empty; malformed values return `Err(...)` instead of silently falling back.
- Boolean parsing accepts `true`/`false`, `1`/`0`, `yes`/`no`, `on`/`off` (case-insensitive after trimming).
- `parseDotenv` handles blank lines, `#` comments, optional `export ` prefix, single- and double-quoted values (`\n`, `\r`, `\t`, `\"`, `\\` escapes inside double quotes), inline ` #` comments on unquoted values, and CRLF/LF endings.

## Validation
```bash
ailang check --package .
ailang check --strict-bytecode
ailang test --package .
ailang pkg quality --strict .
```

## Credits & Inspiration

Typed environment-variable loading, multi-error validation, and pure `.env` parsing are inspired by **pydantic-settings**, **python-dotenv**, **R config**, and **The Twelve-Factor App** configuration conventions.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
