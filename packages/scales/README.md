# sunholo/scales

Map data values to chart coordinates and choose readable tick marks for an axis.
This package is pure and requires no effects.

With `ailang-packages` next to your project, add the following to `ailang.toml`.

```toml
[dependencies]
"sunholo/scales" = { path = "../ailang-packages/packages/scales" }
```

Save the example as `example_test.ail` in your project root. Replace `demo/charts`
with your package name, then run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/charts/example_test

import std/result (unwrap)
import pkg/sunholo/scales/scale (linearScale, applyLinear, clampLinear)

test "map percentages to pixels and clip overflow" {
  let axis = unwrap(linearScale(0.0, 100.0, 0.0, 400.0));
  applyLinear(axis, 25.0) == 100.0 &&
  applyLinear(axis, 125.0) == 500.0 &&
  clampLinear(axis, 125.0) == 400.0
}
```

The `scale` module also provides logarithmic, band and threshold scales. Use
`niceTicks` or `logTicks` from `ticks` to place labels. The `nice` module rounds
intervals to convenient multiples of powers of ten.

See [AGENT.md](AGENT.md) for the full guide.
