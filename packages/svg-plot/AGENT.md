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

## Credits & Inspiration

Standalone SVG rendering conventions inspired by R `ggplot2`, Python `matplotlib`'s SVG backend, and R `svglite`, targeting deterministic W3C SVG 1.1 XML output.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
