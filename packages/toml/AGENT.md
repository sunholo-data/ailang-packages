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
  TString, TInt, TFloat, TBool, TDateTime, TArray, TTable,
  DateTimeKind, OffsetDateTime, LocalDateTime, LocalDate, LocalTime,
  formatError, typeName, tableLookup, getPath,
  asString, asInt, asFloat, asBool, asDateTime, asArray, asTable
)
```

### `sunholo/toml/parser`

```ailang
import pkg/sunholo/toml/parser (parse)
```

| Function | Signature | Notes |
|----------|-----------|-------|
| `parse` | `(string) -> Result[TomlValue, TomlError]` | Returns root `TTable` or structured `{ line, col, message }` error |

Supports: basic/literal/multiline strings (`\b \t \n \f \r \" \\ \uXXXX \UXXXXXXXX`), decimal/hex/oct/bin ints with `_`, floats (`e`/`E`, `inf`, `nan`), booleans, nested arrays with trailing commas, inline tables, `[table]` & `[[array.of.tables]]`, dotted keys, quoted keys, `#` comments, and dates and times.

`TDateTime(kind, text)` keeps a date or time as RFC 3339 text with `T` and `Z` in upper case; the parser has checked it, including the length of the month. Read it with `std/datetime.parseRFC3339` or `parseISODate`. `toJson` writes it as a string. JSON text also loses the difference between `5.0` and `5`: `std/json.encode` writes both as `5`.

`parse` refuses what TOML 1.0 forbids: a table or key defined twice, adding to an inline table or array, leading zeros, misplaced underscores, `.5` and `5.`, integers beyond 64 bits, raw control characters, and code points that are not Unicode characters. `parse` takes a `string`, so bytes that are not UTF-8 have already been replaced by U+FFFD and are not noticed here.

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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [TOML specification](https://toml.io/en/v1.0.0) 1.0.0 | specification | grammar, and many of the values in the test document | Tom Preston-Werner, Pradyun Gedam and others | [MIT](https://github.com/toml-lang/toml/blob/1.0.0/LICENSE) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | general inspiration | One parse function returning a table | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |
| [Tomli](https://github.com/hukkin/tomli) 2.5.0 | general inspiration | One parse function returning a table | Taneli Hukkinen | [MIT](https://github.com/hukkin/tomli/blob/2.5.0/LICENSE) |
| [Tomli-W](https://github.com/hukkin/tomli-w) 1.2.0 | general inspiration | A companion writer | Taneli Hukkinen | [MIT](https://github.com/hukkin/tomli-w/blob/1.2.0/LICENSE) |
| [toml-test](https://github.com/toml-lang/toml-test) | answers checked against | valid and invalid documents for TOML 1.0; none copied | Andrew Gallant, Martin Tournoij and others | [MIT](https://github.com/toml-lang/toml-test/blob/master/COPYING) |

Publications and standards:

- Preston-Werner, T., Gedam, P., et al. (2021). TOML v1.0.0. <https://toml.io/en/v1.0.0> — Language specification.

Expected values in the tests: written by hand, using examples from the TOML specification and README. Version 0.2.0 was also run on the toml-test 1.0 documents, which are not part of the package.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/toml) holds the same list for programs.

## Third-party notices

### TOML specification

`toml_test.ail` reuses examples from the TOML specification and README.

```text
The MIT License

Copyright (c) Tom Preston-Werner

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE.
```
