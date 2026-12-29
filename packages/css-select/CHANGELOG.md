# Changelog

## 0.1.2

- `AGENT.md` says that the root element does not match `:first-child` or `:last-child`. No behaviour change.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: written by hand; no other program was run.
- No behaviour change.

## 0.1.0

Initial release of `sunholo/css_select`:
- Pure CSS selector parser (`parseSelector`) supporting `*`, tag, `#id`, `.class`, `[attr]`, `[attr=v]`, `[attr^=v]`, `[attr$=v]`, `[attr*=v]`, compound selectors, selector lists (`,`), combinators (descendant, `>`, `+`, `~`), `:first-child`, and `:last-child`.
- Pure matchers over `std/xml.XmlNode` (compatible with `std/html` parsed trees): `matches`, `selectAll`, `selectFirst`.
- Proper element-only sibling semantics (ignoring `Text` and `Comment` nodes) and deduplicated document-order `selectAll` results.
- Native frozen Python oracle tests and pure `_smoke.ail`.
