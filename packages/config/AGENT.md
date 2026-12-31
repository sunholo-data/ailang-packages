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
- `.env` keys are `[A-Za-z0-9_.-]+` and **may start with a digit** (`1A=2` parses with key `1A`). This is agreed with `sunholo/dotenv` 0.1.1 and matches python-dotenv; POSIX shells cannot `export` such names, so prefer a leading letter or `_` if the value must reach a shell.

## When to use `sunholo/dotenv` instead

Both packages export a pure `parseDotenvMap` over the same accepted syntax — they are one parser in spirit, and per the joint report they agree on validity (including digit-leading keys). Choose by error type:

| | `sunholo/config` (this package) | `sunholo/dotenv` |
|---|---|---|
| Errors | plain `string` messages (e.g. `Err("Invalid .env line 1: unclosed double quote")`) | structured `DotenvError` values |
| Use when | the error is just shown or logged, or you are already importing config's env loaders | callers need to pattern-match on error kinds (line numbers, categories) |

If you need typed errors, use `sunholo/dotenv` for parsing and keep this package's `loader`/`parse` modules for the environment-variable side.

## Validation
```bash
ailang check --package .
ailang check --strict-bytecode
ailang test --package .
ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [python-dotenv](https://github.com/theskumar/python-dotenv) 1.2.5 | interface modelled on | which .env syntax is accepted: comments, export prefix, quoting, inline comments | Saurabh Kumar and contributors | [BSD-3-Clause](https://github.com/theskumar/python-dotenv/blob/v1.2.5/LICENSE) |
| [pydantic-settings](https://github.com/pydantic/pydantic-settings) 2.16.4 | interface modelled on | Idea of typed settings from environment variables with errors gathered together | Samuel Colvin and other contributors | [MIT](https://github.com/pydantic/pydantic-settings/blob/v2.16.4/LICENSE) |

Publications and standards:

- Wiggins, A. (2011). The Twelve-Factor App, III. Config. <https://12factor.net/config> — Idea of keeping configuration in the environment.

Expected values in the tests: written by hand; no other program was run.

AI agents wrote version 0.2.0. Earlier versions are known only from the git history. The saved logs of that version show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/config) holds the same list for programs.
