# sunholo/csv_stream — Agent Guide

Streaming CSV and strict NDJSON file processor (`[effects] max = ["FS"]`, path dep `../csv`).

Requires AILANG >= 1.8.0 (Core-4 `std/fs.{foldLinesStep,stat,createTemp}` and Core-5 `std/json.decodeStrict`). Local development keeps `ailang = ">=1.6.4"` in `ailang.toml`.

## Import Paths

```ailang
import pkg/sunholo/csv_stream/stream (
  CsvStreamError, IoError, CsvParseError, JsonError, InvalidLimit,
  CsvRowCount, CsvFilterResult,
  parseCsvLine, decodeNdjsonLine, formatStreamError,
  fileSizeBytes, foldCsvLines, countCsvDataRows, filterCsvToRows, foldNdjsonFile
)
```

## Notes

- Uses Core-4 `std/fs.foldLinesStep` with `std/iter.FoldStep` (`Continue` / `Stop`) for constant-memory streaming and early termination.
- `foldNdjsonFile` and `decodeNdjsonLine` use Core-5 `std/json.decodeStrict`, rejecting duplicate object keys per RFC 8259.
- `filterCsvToRows` stops reading the file as soon as `maxRows` matching rows are collected (reads one extra match only to set `truncated = true`).

## Validation

```sh
ailang lock
ailang check --package .
ailang check --strict-bytecode stream.ail
ailang check --strict-bytecode _smoke.ail
ailang test --package .
HOME=/tmp AILANG_DEV_STDLIB=1 ailang pkg quality --strict .
HOME=/tmp ailang pkg tree
```

## Credits & Inspiration

Streaming file processing patterns inspired by Python `csv` and R `readr`, combining `sunholo/csv` (RFC 4180) with strict RFC 8259 NDJSON line-by-line decoding.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
