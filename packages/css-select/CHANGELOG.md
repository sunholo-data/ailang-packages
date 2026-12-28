# Changelog

## 0.1.0

Initial release of `sunholo/css_select`:
- Pure CSS selector parser (`parseSelector`) supporting `*`, tag, `#id`, `.class`, `[attr]`, `[attr=v]`, `[attr^=v]`, `[attr$=v]`, `[attr*=v]`, compound selectors, selector lists (`,`), combinators (descendant, `>`, `+`, `~`), `:first-child`, and `:last-child`.
- Pure matchers over `std/xml.XmlNode` (compatible with `std/html` parsed trees): `matches`, `selectAll`, `selectFirst`.
- Proper element-only sibling semantics (ignoring `Text` and `Comment` nodes) and deduplicated document-order `selectAll` results.
- Native frozen Python oracle tests and pure `_smoke.ail`.
