# sunholo/table_clean

Normalize messy headers, remove empty rows and compare schemas before combining
tables. This package is pure and requires no effects.

With `ailang-packages` next to your project, add the following to `ailang.toml`.

```toml
[dependencies]
"sunholo/table_clean" = { path = "../ailang-packages/packages/table-clean" }
```

Save the example as `example_test.ail` in your project root. Replace `demo/charts`
with your package name, then run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/charts/example_test

import pkg/sunholo/table_clean/clean (cleanName)

test "normalize imported headers" {
  cleanName("HTTPCode") == "http_code" &&
  cleanName("2026 Sales") == "x_2026_sales"
}
```

In `clean`, `cleanNames` applies the same rules across a table and adds suffixes
such as `_2` to resolve collisions. Use `dedupRows` to keep the first row for
each key, `tabyl` for counts and percentages, or `crosstab` for counts by two
columns.

See [AGENT.md](AGENT.md) for the full guide.
