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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [NDJSON specification](https://github.com/ndjson/ndjson-spec) | specification | one JSON value per line | Thorsten Hoeger, Chris Dew, Finn Pauls and Jim Wilson | [see repository](https://github.com/ndjson/ndjson-spec) |

Publications and standards:

- Bray, T. (Ed.) (2017). The JavaScript Object Notation (JSON) Data Interchange Format. RFC 8259 (STD 90), IETF. <https://doi.org/10.17487/RFC8259> — JSON syntax of each NDJSON line.

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/csv-stream) holds the same list for programs.
