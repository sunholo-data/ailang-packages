# Changelog

## 0.1.0

Initial release of `sunholo/toml`:
- Core `TomlValue` ADT, `TomlEntry`, `TomlError`, and typed accessors (`sunholo/toml/types`).
- Pure TOML 1.0 parser (`sunholo/toml/parser`) covering basic/literal/multiline strings with escapes, decimal/hex/oct/bin ints with underscores, floats (`inf`/`nan`/exponents), bools, nested arrays, inline tables, `[table]`/`[[array.of.tables]]`, dotted keys, comments, and line/col errors.
- JSON converter and canonical TOML serializer (`sunholo/toml/format`).
- Frozen Python 3 `tomllib` oracle test suite and round-trip properties.
