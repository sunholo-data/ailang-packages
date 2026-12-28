# sunholo/css_select

## When to use this package
Pure CSS selector parser and matcher over `std/xml.XmlNode` trees, including documents and fragments parsed with `std/html` (`[effects] max = []`, 0 external dependencies).

## Quick start
```ailang
import std/html (parse as parseHtml)
import std/xml (getText)
import pkg/sunholo/css_select/css_select (parseSelector, selectAll, selectFirst, matches)

-- parseSelector("div.card > a[href^='https']")
```

## Exported types & functions (`sunholo/css_select/css_select`)
- Types: `AttrOp`, `SimpleSelector`, `Combinator`, `ComplexSelector`, `SelectorList`.
- `parseSelector(input: string) -> Result[SelectorList, string]`
- `matches(sel: SelectorList, node: XmlNode) -> bool`
- `selectAll(sel: SelectorList, root: XmlNode) -> [XmlNode]`
- `selectFirst(sel: SelectorList, root: XmlNode) -> Option[XmlNode]`

## Supported selectors
- Simple: `*`, tag (including `-`, `_`), `#id`, `.class`, `[attr]`, `[attr=v]`, `[attr^=v]`, `[attr$=v]`, `[attr*=v]`, `:first-child`, `:last-child`. Attribute names may include `:`.
- Compound selectors (e.g. `li.item.active[data-id="2"]:last-child`).
- Combinators: descendant (`A B`), child (`A > B`), adjacent sibling (`A + B`), general sibling (`A ~ B`).
- Selector lists (`A, B, C`) evaluated in document order with no duplicate nodes.
- Attribute values may be unquoted, single-quoted, or double-quoted (with backslash escapes). Empty values for `^=`, `$=`, and `*=` match nothing per CSS Selectors Level 3.

## Notes
- Sibling combinators (`+`, `~`) and `:first-child`/`:last-child` consider **element** siblings only (`Text` and `Comment` nodes are ignored).
- `selectAll` and `selectFirst` inspect `root` itself and all descendant elements in pre-order.
- `matches(sel, node)` evaluates `node` without parent or sibling context (useful for simple and compound selectors).
- Tag matching is exact (note that `std/html` lowercases HTML tag and attribute names during parsing).

## Validation
```bash
ailang check --package .
ailang check --strict-bytecode css_select.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits & Inspiration

Selector matching ergonomics inspired by Python `cssselect`, `soupsieve`, and R `rvest`, following W3C Selectors Level 3 semantics.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
