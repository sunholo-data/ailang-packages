# Changelog

## Unreleased

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.

## 0.1.0

Initial release of `sunholo/svg_plot`:
- Pure standalone deterministic SVG renderer (`sunholo/svg_plot/svg`): `SvgOptions`, `defaultSvgOptions`, `escapeXmlAttr`, `formatTickLabel`, `renderSvg`, and `renderSvgWith`.
- Renders well-formed XML-escaped `<svg xmlns="http://www.w3.org/2000/svg" viewBox="...">` with background, title, panel, gridlines, axes, nice ticks (`sunholo/scales/ticks.niceTicks`), formatted tick labels (`sunholo/format_num/format`), legend, and marks for `Point` (scatter), `Line`, `Area`, `Bar` (categorical and histogram `BinRange`), `Box` (`BoxStats`), and `Rect` (heatmap via `sunholo/color/palette.samplePalette`).
- Verified well-formed XML output with `std/xml.parse` across all chart types, special-character escaping, and property tests.
