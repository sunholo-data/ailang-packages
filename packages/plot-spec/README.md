# sunholo/plot_spec

Describe a chart once and export it as Vega-Lite v5 JSON or pass it to
[svg_plot](../svg-plot/) for a standalone SVG. This package is pure and requires
no effects.

With `ailang-packages` next to your project, add the following to `ailang.toml`.

```toml
[dependencies]
"sunholo/plot_spec" = { path = "../ailang-packages/packages/plot-spec" }
```

Save the example as `example_test.ail` in your project root. Replace `demo/charts`
with your package name, then run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/charts/example_test

import std/string (contains)
import pkg/sunholo/plot_spec/spec (linePlot, withTitle)
import pkg/sunholo/plot_spec/vegalite (toVegaLiteJson)

test "include the chart title in Vega-Lite JSON" {
  let trend = linePlot([(1.0, 12.0), (2.0, 19.0)]);
  let json = toVegaLiteJson(withTitle(trend, "Weekly orders"));
  contains(json, "Weekly orders") && contains(json, "line")
}
```

The `spec` module builds charts and adds layers, axis labels and themes. In
`vegalite`, use `toVegaLite` for a JSON value or `toVegaLiteJson` for a string.

See [AGENT.md](AGENT.md) for the full guide.
