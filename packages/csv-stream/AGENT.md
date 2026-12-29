# sunholo/csv_stream — Agent Guide

Streaming CSV and strict NDJSON file processor (`[effects] max = ["FS"]`, path dep `../csv`).

Requires AILANG >= 1.7.0 (`std/fs.{foldChunksStep,foldLinesStep,stat,createTemp}` and `std/json.decodeStrict`).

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

- Reads the file in chunks with `std/iter.FoldStep` (`Continue` / `Stop`), so memory does not grow with the file and a fold can stop early.
- A quoted field may contain line breaks, and `\r\n` inside one is kept. A quote that is never closed is an error, found only at the end of the file, and everything after it is held in memory until then.
- Rows and skipped lines are the same as in `sunholo/csv`: with `skipEmptyLines`, a line of only spaces is skipped only when `trimFields` is also set.
- Lines end in `\n` or `\r\n`. A file with lone `\r` line ends is refused: the error is `CSV stream invalid argument: expected a single CSV line: found a lone carriage return (\r) used as a line end; csv_stream reads lines that end in \n or \r\n, not lone \r` (`InvalidLimit`). This is deliberate — `std/fs` hands the reader the file in `\n`-split chunks, so a bare-`\r`-terminated file would have to be read whole. Use `sunholo/csv` to read such files. A `\r` inside a quoted field is kept.
- `countCsvDataRows` and the other functions treat the first line as a header only when `hasHeader` is `true`; `defaultOptions()` has it `false`, so the header is then counted as a data row.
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
