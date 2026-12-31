# sunholo/plot_spec

Pure declarative Grammar-of-Graphics / Vega-Lite v5 JSON plot specification builder built on `sunholo/color` and `sunholo/scales`. Zero effects (`[effects] max = []`).

## Dependencies

- `sunholo/color` (path `../color`)
- `sunholo/scales` (path `../scales`)

## Modules

- `sunholo/plot_spec/spec` — ADTs (`MarkType`, `Datum`, `Series`, `AxisSpec`, `LegendSpec`, `PlotTheme`, `PlotSpec`), defaults (`defaultTheme`, `defaultAxis`, `defaultLegend`, `emptySpec`), builders (`scatter`, `scatterSeries`, `linePlot`, `barChart`, `histogram`, `boxPlot`, `heatmap`), layers (`intervalBand`, `stepPoints`, `stepBand`), `expandNiceDomain`, and immutable modifiers (`withTitle`, `withSize`, `withXLabel`, `withYLabel`, `withPalette`, `withTheme`, `withLegend`, `addLayer`).
- `sunholo/plot_spec/vegalite` — `markName`, `toVegaLite` (`std/json.Json`), and `toVegaLiteJson` (`string`).

## Import Example

```ailang
import pkg/sunholo/plot_spec/spec (scatter, withTitle, withXLabel, withYLabel)
import pkg/sunholo/plot_spec/vegalite (toVegaLiteJson)

let spec = withYLabel(withXLabel(withTitle(scatter([(1.0, 2.0), (3.0, 4.0)]), "Demo"), "X"), "Y")
let json = toVegaLiteJson(spec)
```

## Bands and step curves

`intervalBand(name, [(x, lo, hi)], color)` makes a layer that fills the space between two curves. `stepPoints` and `stepBand` turn points into steps, for survival curves and the like.

```ailang
let spec = addLayer(addLayer(emptySpec(640, 400), intervalBand("95%", stepBand(limits), None)), { name: "Survival", mark: Line, data: map(\(x, y). XY(x, y, "Survival"), stepPoints(curve)), color: None })
```

Bands are drawn in Vega-Lite JSON and by `sunholo/svg_plot` 0.2.0 or later. Add the band before the line.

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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Tailwind CSS](https://github.com/tailwindlabs/tailwindcss) 3.4.17 | data from | Three gray values in the default theme | Tailwind Labs, Inc. | [MIT](https://github.com/tailwindlabs/tailwindcss/blob/v3.4.17/LICENSE) |
| [Vega-Lite](https://github.com/vega/vega-lite) 6.5.0 | specification | JSON output format | University of Washington Interactive Data Lab | [BSD-3-Clause](https://github.com/vega/vega-lite/blob/v6.5.0/LICENSE) |
| [Vega-Altair](https://github.com/vega/altair) 6.4.0 | general inspiration | Declarative chart style in general | Vega-Altair Developers | [BSD-3-Clause](https://github.com/vega/altair/blob/v6.4.0/LICENSE) |
| [ggplot2 (R)](https://cran.r-project.org/package=ggplot2) 4.0.5 | general inspiration | Declarative chart style in general | Hadley Wickham and the ggplot2 core developer team | [MIT](https://cran.r-project.org/package=ggplot2) |

Publications and standards:

- Satyanarayan, A., Moritz, D., Wongsuphasawat, K. and Heer, J. (2017). Vega-Lite: a grammar of interactive graphics. IEEE Transactions on Visualization and Computer Graphics, 23(1), 341-350. <https://doi.org/10.1109/TVCG.2016.2599030> — Output format.
- Wilkinson, L. (2005). The Grammar of Graphics, 2nd edition. Springer. — Shape of the API.

Expected values in the tests: written by hand; no other program was run. Charts with two layers were also rendered with Vega-Lite (through vl-convert) and looked at; the other chart types were not.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/plot-spec) holds the same list for programs.
