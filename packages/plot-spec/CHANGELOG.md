# Changelog

## 0.2.0

- **Charts with several layers were wrong in Vega-Lite**: every layer drew the points of all layers. Each layer now has its own `data`, and there is no `data` at the top level of such a chart.
- New: `intervalBand` draws a band such as a 95% interval, and `stepPoints` and `stepBand` make step curves.
- New `Datum` constructor `Interval`. Code that matches on every `Datum` needs a case for it.
- Ships the licence text, and lists its sources in `ailang.toml`.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: written by hand; no other program was run; the output was not validated against the Vega-Lite schema.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.
- Uses `sunholo/color` 0.2.1, `sunholo/scales` 0.2.0.

## 0.1.0

Initial release of `sunholo/plot_spec`:
- Declarative chart ADT (`sunholo/plot_spec/spec`): `MarkType` (`Point | Line | Bar | Area | Box | Rect`), `Datum` (`XY | Category | BinRange | BoxStats | HeatCell`), `Series`, `AxisSpec`, `LegendSpec`, `PlotTheme` (`defaultTheme`), `PlotSpec`, convenience builders (`scatter`, `scatterSeries`, `linePlot`, `barChart`, `histogram`, `boxPlot`, `heatmap`), and immutable modifiers (`withTitle`, `withSize`, `withXLabel`, `withYLabel`, `withPalette`, `withTheme`, `withLegend`, `addLayer`).
- Vega-Lite v5 JSON serializer (`sunholo/plot_spec/vegalite`): `markName`, `toVegaLite`, `toVegaLiteJson` using `std/json` and `sunholo/color/convert.toHex`.
- Frozen JSON schema/structure oracle tests and round-trip/dimension property tests.
