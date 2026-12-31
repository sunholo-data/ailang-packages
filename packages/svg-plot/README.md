# sunholo/svg_plot

Render a [plot_spec](../plot-spec/) chart as a standalone SVG string. This
package is pure and requires no effects.

With `ailang-packages` next to your project, add the following to `ailang.toml`.

```toml
[dependencies]
"sunholo/svg_plot" = { path = "../ailang-packages/packages/svg-plot" }
"sunholo/plot_spec" = { path = "../ailang-packages/packages/plot-spec" }
```

Save the example as `example_test.ail` in your project root. Replace `demo/charts`
with your package name, then run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/charts/example_test

import std/string (contains)
import pkg/sunholo/plot_spec/spec (scatter, withTitle)
import pkg/sunholo/svg_plot/svg (renderSvg)

test "escape the chart title in SVG" {
  let points = scatter([(1.0, 4.0), (2.0, 3.0)]);
  let svg = renderSvg(withTitle(points, "Supply & demand"));
  contains(svg, "<svg") && contains(svg, "Supply &amp; demand")
}
```

In `svg`, use `renderSvgWith` with a modified `defaultSvgOptions()` record to
adjust settings such as `pointRadius`. The module also exports `formatTickLabel`
and `escapeXmlAttr`.

See [AGENT.md](AGENT.md) for the full guide.
