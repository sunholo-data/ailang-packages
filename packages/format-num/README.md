# sunholo/format_num

Format numbers, currencies, byte counts and durations for display.
This package is pure and requires no effects.

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/format_num" = { path = "../ailang-packages/packages/format-num" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import pkg/sunholo/format_num/format (formatBytes, IEC, SI)

test "choose binary or decimal units" {
  formatBytes(2048, IEC, 1) == "2.0 KiB" &&
  formatBytes(2048, SI, 2) == "2.05 KB"
}
```

The `format` module also provides `formatPercent` for fractions,
`formatCurrency` for configurable currency output and `formatDurationMs`
for elapsed time in milliseconds.

See [AGENT.md](AGENT.md) for the full guide.
