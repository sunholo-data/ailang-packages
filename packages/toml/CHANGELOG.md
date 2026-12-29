# Changelog

## 0.2.0

- `parse` refuses documents that TOML 1.0 forbids and that 0.1.1 accepted. Among them: a table defined twice (its keys were merged), adding to an inline table or array, `007`, `1__0`, `.5`, `5.`, integers beyond 64 bits (hexadecimal ones wrapped round), a trailing comma in an inline table, raw control characters, and escapes that are not Unicode characters.
- Dates and times are read as the new value `TDateTime(kind, text)`, with `asDateTime` and `DateTimeKind`. Code that matches every case of `TomlValue` needs one more.
- Multi-line strings may end in one or two extra quotes.
- `stringify` and `formatKey` escape control characters; before, their output could be invalid TOML.
- Checked with toml-test 1.0: 460 of 460 invalid and 205 of 205 valid documents, leaving out the documents that are not UTF-8.

## 0.1.1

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
