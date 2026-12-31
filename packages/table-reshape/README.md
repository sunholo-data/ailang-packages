# sunholo/table_reshape

Turn columns into rows, split or combine text fields and fill gaps in
[table_core](../table-core/) tables. This package is pure and requires no
effects.

With `ailang-packages` next to your project, add the following to `ailang.toml`.

```toml
[dependencies]
"sunholo/table_reshape" = { path = "../ailang-packages/packages/table-reshape" }
"sunholo/table_core" = { path = "../ailang-packages/packages/table-core" }
```

Save the example as `example_test.ail` in your project root. Replace `demo/charts`
with your package name, then run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/charts/example_test

import std/result (unwrap)
import pkg/sunholo/table_core/types (colIntDense)
import pkg/sunholo/table_core/table (fromColumns, toStringRows)
import pkg/sunholo/table_reshape/reshape (pivotLonger)

test "turn quarterly totals into one row per quarter" {
  let totals = unwrap(fromColumns([
    { name: "Q1", col: colIntDense([12]) },
    { name: "Q2", col: colIntDense([19]) }
  ]));
  let sales = unwrap(pivotLonger(totals, ["Q1", "Q2"], "quarter", "sales"));
  toStringRows(sales) == [["Q1", "12"], ["Q2", "19"]]
}
```

In `reshape`, `pivotLonger` requires the selected columns to have the same type.
Use `pivotWider` for the reverse operation, `separate` and `unite` for text, and
`fillDown` or `fillUp` to copy neighboring values into missing cells.

See [AGENT.md](AGENT.md) for the full guide.
