# sunholo/csv

Read and write CSV or TSV strings, map headers to fields and infer column types.
This package is pure and requires no effects.

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/csv" = { path = "../ailang-packages/packages/csv" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/result (Ok)
import pkg/sunholo/csv/parser (parse, stringify)

test "keep a comma inside one field" {
  let rows = [["city", "year"], ["Portland, OR", "2026"]];
  parse(stringify(rows)) == Ok(rows)
}
```

Use `types.tsvOptions` with `parseWith` for tab-separated input. The `parser`
module also provides `parseRecords` for header-based maps and `inferSchema`
for column types. For large files, see [csv_stream](../csv-stream/).

See [AGENT.md](AGENT.md) for the full guide.
