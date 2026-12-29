# Changelog

## Unreleased

- A line that holds a lone carriage return is now refused with an error that says so: `CSV stream invalid argument: expected a single CSV line: found a lone carriage return (\r) used as a line end; csv_stream reads lines that end in \n or \r\n, not lone \r`. Before, the message was the generic "expected a single CSV line, got multiple records", which did not name the cause. Reading files whose lines end in a bare `\r` stays unsupported (as documented in `AGENT.md`; use `sunholo/csv` for those) — the report that asked for support or a named error is answered with the named error, since supporting bare `\r` would cost the chunked streaming that this package exists for. Lines ending in `\n` or `\r\n`, and `\r` inside quoted fields, are unchanged. Found by reference-checks against `sunholo/csv` and Python's `csv`, which both read bare-`\r` files as rows.

## 0.2.1

- Uses `csv` 0.1.2, so both can be installed together. No other change.

## 0.2.0

- Quoted fields may contain line breaks. Before, such a file was refused with "unclosed quote". `\r\n` inside quotes is kept.
- Lines are treated as in `sunholo/csv`: a line of only spaces is a row, unless `trimFields` is set, and an empty line is a row when `skipEmptyLines` is `false`. Both were dropped before.
- Checked with six random files of 9,000 rows: the rows are those of `sunholo/csv`. Speed is unchanged.
- `AGENT.md`: the AILANG version needed is 1.7.0, not 1.8.0, and `hasHeader` decides whether `countCsvDataRows` counts the header.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Uses `sunholo/csv` 0.1.1.
- No behaviour change.

## 0.1.0

- Initial Layer 4 streaming release built on `sunholo/csv` and Core-4 `std/fs` (`[effects] max = ["FS"]`).
- Requires AILANG >= 1.8.0 (Core-4 `std/fs.{foldLinesStep,stat,createTemp}` and Core-5 `std/json.decodeStrict`).
- `sunholo/csv_stream/stream`: `foldCsvLines`, `countCsvDataRows`, `filterCsvToRows`, `foldNdjsonFile`, `fileSizeBytes`, `parseCsvLine`, `decodeNdjsonLine`, `formatStreamError`.
- Streaming temp-file tests covering early termination (`Stop`), header/empty-line handling, `maxRows` truncation, and duplicate-key rejection in NDJSON via `decodeStrict`.
