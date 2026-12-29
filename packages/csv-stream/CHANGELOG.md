# Changelog

## Unreleased

- Read bare carriage returns as CSV record separators and preserve them inside quotes.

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
