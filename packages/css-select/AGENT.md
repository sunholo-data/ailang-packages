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
- Sibling combinators (`+`, `~`) and `:first-child`/`:last-child` consider **element** siblings only (`Text` and `Comment` nodes are ignored). The root element matches neither, as in Selectors Level 3; Selectors Level 4 and soupsieve let it match.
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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Soup Sieve](https://github.com/facelessuser/soupsieve) 4.1.6 | general inspiration | Select all, select first, matches | Isaac Muse | [MIT](https://github.com/facelessuser/soupsieve/blob/4.1.6/LICENSE.md) |
| [rvest (R)](https://cran.r-project.org/package=rvest) 1.1.0 | general inspiration | Select all, select first, matches | Hadley Wickham | [MIT](https://cran.r-project.org/package=rvest) |

Publications and standards:

- Çelik, T., Etemad, E. J., Glazman, D., Hickson, I., Linss, P., Williams, J. (2018). Selectors Level 3. W3C Recommendation. <https://www.w3.org/TR/selectors-3/> — Selector grammar and semantics.

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/css-select) holds the same list for programs.
