# Changelog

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
