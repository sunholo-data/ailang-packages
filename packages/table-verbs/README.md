# sunholo/table_verbs

Filter, sort, group and join tables built with [table_core](../table-core/).
This package is pure and requires no effects.

With `ailang-packages` next to your project, add the following to `ailang.toml`.

```toml
[dependencies]
"sunholo/table_verbs" = { path = "../ailang-packages/packages/table-verbs" }
"sunholo/table_core" = { path = "../ailang-packages/packages/table-core" }
```

Save the example as `example_test.ail` in your project root. Replace `demo/charts`
with your package name, then run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/charts/example_test

import std/result (unwrap)
import pkg/sunholo/table_core/types (colStrDense)
import pkg/sunholo/table_core/table (fromColumns, toStringRows)
import pkg/sunholo/table_verbs/verbs (distinct)

test "keep cities in order of first appearance" {
  let trips = unwrap(fromColumns([
    { name: "city", col: colStrDense(["Oslo", "Lima", "Oslo"]) }
  ]));
  let cities = unwrap(distinct(trips, ["city"]));
  toStringRows(cities) == [["Oslo"], ["Lima"]]
}
```

Use `verbs` for `selectCols`, `arrange`, `groupBy` and `summarize`. The `join`
module provides inner, left, semi and anti joins. A missing key never matches
another missing key.

See [AGENT.md](AGENT.md) for the full guide.
