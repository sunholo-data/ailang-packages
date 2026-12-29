# sunholo/svg_plot

Pure deterministic standalone SVG renderer built on `sunholo/plot_spec`, `sunholo/color`, `sunholo/scales`, and `sunholo/format_num`. Zero effects (`[effects] max = []`).

## Dependencies

- `sunholo/plot_spec` (path `../plot-spec`)
- `sunholo/color` (path `../color`)
- `sunholo/scales` (path `../scales`)
- `sunholo/format_num` (path `../format-num`)

## Module

- `sunholo/svg_plot/svg` — `SvgOptions`, `defaultSvgOptions`, `escapeXmlAttr`, `formatTickLabel`, `renderSvg`, `renderSvgWith`.

## Import Example

```ailang
import pkg/sunholo/plot_spec/spec (scatter, withTitle, withXLabel, withYLabel)
import pkg/sunholo/svg_plot/svg (defaultSvgOptions, renderSvg, renderSvgWith)

let spec = withYLabel(withXLabel(withTitle(scatter([(1.0, 2.0), (3.0, 4.0)]), "Demo"), "X"), "Y")
let svg = renderSvg(spec)
let custom = renderSvgWith({ defaultSvgOptions() | pointRadius: 5.0 }, spec)
```

## Several series on one chart

Layers that draw bars or boxes on the same category stand side by side and share the width of the category. Histogram layers are drawn over each other, half transparent.

## Validation

```bash
ailang lock
ailang check --package .
ailang check --strict-bytecode svg.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg tree
HOME=/tmp ailang pkg quality --no-run --strict .
```

> Note: `HOME=/tmp ailang pkg quality --no-run --strict .` is used during local dev while local path dependencies are unpublished (see swarm policy #77). `_smoke.ail` is verified directly via `ailang run --entry main _smoke.ail`.

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Matplotlib](https://github.com/matplotlib/matplotlib) 3.11.2 | data from | Two fallback colour values | John D. Hunter, Michael Droettboom and the Matplotlib development team | [Matplotlib licence (PSF-style)](https://github.com/matplotlib/matplotlib/blob/v3.11.2/LICENSE/LICENSE) |
| [Scalable Vector Graphics (SVG) 1.1](https://www.w3.org/TR/SVG11/) | specification | Output elements | W3C SVG Working Group | [W3C document licence](https://www.w3.org/copyright/document-license/) |
| [ggplot2 (R)](https://cran.r-project.org/package=ggplot2) 4.0.5 | general inspiration | Look of the charts in general | Hadley Wickham and the ggplot2 core developer team | [MIT](https://cran.r-project.org/package=ggplot2) |

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/svg-plot) holds the same list for programs.
