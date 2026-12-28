# sunholo/plot_spec

Pure declarative Grammar-of-Graphics / Vega-Lite v5 JSON plot specification builder built on `sunholo/color` and `sunholo/scales`. Zero effects (`[effects] max = []`).

## Dependencies

- `sunholo/color` (path `../color`)
- `sunholo/scales` (path `../scales`)

## Modules

- `sunholo/plot_spec/spec` — ADTs (`MarkType`, `Datum`, `Series`, `AxisSpec`, `LegendSpec`, `PlotTheme`, `PlotSpec`), defaults (`defaultTheme`, `defaultAxis`, `defaultLegend`, `emptySpec`), builders (`scatter`, `scatterSeries`, `linePlot`, `barChart`, `histogram`, `boxPlot`, `heatmap`), `expandNiceDomain`, and immutable modifiers (`withTitle`, `withSize`, `withXLabel`, `withYLabel`, `withPalette`, `withTheme`, `withLegend`, `addLayer`).
- `sunholo/plot_spec/vegalite` — `markName`, `toVegaLite` (`std/json.Json`), and `toVegaLiteJson` (`string`).

## Import Example

```ailang
import pkg/sunholo/plot_spec/spec (scatter, withTitle, withXLabel, withYLabel)
import pkg/sunholo/plot_spec/vegalite (toVegaLiteJson)

let spec = withYLabel(withXLabel(withTitle(scatter([(1.0, 2.0), (3.0, 4.0)]), "Demo"), "X"), "Y")
let json = toVegaLiteJson(spec)
```

## Validation

```bash
ailang lock
ailang check --package .
ailang check --strict-bytecode spec.ail
ailang check --strict-bytecode vegalite.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg tree
HOME=/tmp ailang pkg quality --no-run --strict .
```

> Note: `HOME=/tmp ailang pkg quality --no-run --strict .` is used during local dev while path dependencies (`sunholo/color`, `sunholo/scales`) are unpublished (see swarm policy #77). `_smoke.ail` is verified directly via `ailang run --entry main _smoke.ail`.

## Credits & Inspiration

Declarative Grammar-of-Graphics chart specification inspired by R `ggplot2`, Python `Altair`, and the Vega-Lite v5 JSON specification.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
