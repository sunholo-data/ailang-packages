# sunholo/toml

Pure TOML 1.0 parser, `std/json` converter, and canonical serializer. Zero external package dependencies and zero effects (`[effects] max = []`).

## Modules

- `sunholo/toml/types` — `TomlValue` ADT, `TomlEntry`, `TomlError`, typed accessors.
- `sunholo/toml/parser` — Recursive-descent TOML 1.0 parser with 1-based line/col errors.
- `sunholo/toml/format` — `toJson`, `toJsonString`, `formatKey`, and `stringify`.

## Import Paths & Signatures

### `sunholo/toml/types`

```ailang
import pkg/sunholo/toml/types (
  TomlEntry, TomlValue, TomlError,
  TString, TInt, TFloat, TBool, TArray, TTable,
  formatError, typeName, tableLookup, getPath,
  asString, asInt, asFloat, asBool, asArray, asTable
)
```

### `sunholo/toml/parser`

```ailang
import pkg/sunholo/toml/parser (parse)
```

| Function | Signature | Notes |
|----------|-----------|-------|
| `parse` | `(string) -> Result[TomlValue, TomlError]` | Returns root `TTable` or structured `{ line, col, message }` error |

Supports: basic/literal/multiline strings (`\b \t \n \f \r \" \\ \uXXXX \UXXXXXXXX`), decimal/hex/oct/bin ints with `_`, floats (`e`/`E`, `inf`, `nan`), booleans, nested arrays with trailing commas, inline tables, `[table]` & `[[array.of.tables]]`, dotted keys, quoted keys, and `#` comments.

### `sunholo/toml/format`

```ailang
import pkg/sunholo/toml/format (toJson, toJsonString, formatKey, stringify)
```

| Function | Signature | Notes |
|----------|-----------|-------|
| `toJson` | `(TomlValue) -> Json` | Converts to `std/json.Json` |
| `toJsonString` | `(TomlValue) -> string` | Compact JSON string via `std/json.encode` |
| `formatKey` | `(string) -> string` | Quotes non-bare keys |
| `stringify` | `(TomlValue) -> string` | Canonical TOML output (round-trips through `parse`) |

## Validation

```bash
ailang check --package .
ailang check --strict-bytecode types.ail
ailang check --strict-bytecode parser.ail
ailang check --strict-bytecode format.ail
ailang test --package .
ailang pkg quality --strict .
```

## Credits & Inspiration

Parsing, JSON conversion, and serialization follow the **TOML v1.0.0 Specification** and are inspired by **Python `tomllib`** and **tomli-w**.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
