# sunholo/csv_stream

Process CSV and newline-delimited JSON files incrementally with AILANG 1.7 or later.
File operations require `FS`. The line decoders are pure.

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/csv_stream" = { path = "../ailang-packages/packages/csv-stream" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/result (Err)
import pkg/sunholo/csv_stream/stream (decodeNdjsonLine, JsonError)

test "reject a duplicate key in one JSON record" {
  match decodeNdjsonLine("{\"id\":1,\"id\":2}") {
    Err(JsonError(_)) => true,
    _ => false
  }
}
```

In `stream`, use `foldCsvLines` for CSV records with quoted line breaks or
`foldNdjsonFile` for JSON records. Both folds support early stopping.
`filterCsvToRows` collects up to a specified number of matches.

See [AGENT.md](AGENT.md) for the full guide.
