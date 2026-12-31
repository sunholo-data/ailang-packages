# sunholo/table_core

Build a table from typed columns or rows and keep missing values distinct from
zero and empty strings. This package is pure and requires no effects.

With `ailang-packages` next to your project, add the following to `ailang.toml`.

```toml
[dependencies]
"sunholo/table_core" = { path = "../ailang-packages/packages/table-core" }
```

Save the example as `example_test.ail` in your project root. Replace `demo/charts`
with your package name, then run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/charts/example_test

import std/result (unwrap)
import std/option (Some, None)
import pkg/sunholo/table_core/types (colInt)
import pkg/sunholo/table_core/table (fromColumns, toStringRowsWith)

test "keep zero and mark only the missing reading" {
  let readings = unwrap(fromColumns([{ name: "mm", col: colInt([Some(0), None]) }]));
  toStringRowsWith("missing", readings) == [["0"], ["missing"]]
}
```

The `types` module defines cells, columns and errors. In `table`, `fromColumns`
rejects duplicate names and unequal lengths. Use `sliceRows` to take a range of
rows or `bindRows` to combine tables with the same schema.

See [AGENT.md](AGENT.md) for the full guide.
