# Changelog

## Unreleased

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on, with third-party notices.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: written by hand, using examples from the TOML specification and README; `tomllib` was not run.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

Initial release of `sunholo/toml`:
- Core `TomlValue` ADT, `TomlEntry`, `TomlError`, and typed accessors (`sunholo/toml/types`).
- Pure TOML 1.0 parser (`sunholo/toml/parser`) covering basic/literal/multiline strings with escapes, decimal/hex/oct/bin ints with underscores, floats (`inf`/`nan`/exponents), bools, nested arrays, inline tables, `[table]`/`[[array.of.tables]]`, dotted keys, comments, and line/col errors.
- JSON converter and canonical TOML serializer (`sunholo/toml/format`).
- Frozen Python 3 `tomllib` oracle test suite and round-trip properties.
