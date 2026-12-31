# Changelog

## 0.2.0

- Draws the bands of `sunholo/plot_spec` 0.2.0.
- Other charts look the same as before.
- Ships the licence text, and lists its sources in `ailang.toml`.

## 0.1.2

- Two or more bar or box layers with the same categories stand side by side. Before, they were drawn at the same place and the last one hid the others.
- Two or more histogram layers are half transparent, so that all of them can be seen.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Uses `sunholo/plot_spec` 0.1.1, `sunholo/color` 0.2.1, `sunholo/scales` 0.2.0, `sunholo/format_num` 0.1.1.
- No behaviour change.

## 0.1.0

Initial release of `sunholo/svg_plot`:
- Pure standalone deterministic SVG renderer (`sunholo/svg_plot/svg`): `SvgOptions`, `defaultSvgOptions`, `escapeXmlAttr`, `formatTickLabel`, `renderSvg`, and `renderSvgWith`.
- Renders well-formed XML-escaped `<svg xmlns="http://www.w3.org/2000/svg" viewBox="...">` with background, title, panel, gridlines, axes, nice ticks (`sunholo/scales/ticks.niceTicks`), formatted tick labels (`sunholo/format_num/format`), legend, and marks for `Point` (scatter), `Line`, `Area`, `Bar` (categorical and histogram `BinRange`), `Box` (`BoxStats`), and `Rect` (heatmap via `sunholo/color/palette.samplePalette`).
- Verified well-formed XML output with `std/xml.parse` across all chart types, special-character escaping, and property tests.
