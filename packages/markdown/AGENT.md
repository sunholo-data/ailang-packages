# sunholo/markdown

Pure CommonMark-subset AST parser, XSS-safe HTML renderer, and plain-text extractor. Zero external package dependencies and zero effects (`[effects] max = []`).

## Modules

- `sunholo/markdown/ast` — `Block` (`Heading`, `Paragraph`, `CodeBlock`, `BlockQuote`, `BulletList`, `OrderedList`, `ThematicBreak`, `Table`), `Inline` (`Text`, `Strong`, `Emph`, `Code`, `Link`, `Image`, `SoftBreak`, `HardBreak`), `TableCell`, `TableRow`, `isValidHeadingLevel`, `clampHeadingLevel`, `blockKind`, `inlineKind`.
- `sunholo/markdown/parser` — `parse(md)`, `parseInlines(s)`.
- `sunholo/markdown/render` — `escapeHtml`, `isSafeUrl`, `sanitizeUrl`, `toHtml`, `toPlainText`, `renderHtml`.

## Known differences from CommonMark

- Emphasis: `*` opens emphasis even before a space or next to punctuation, so `a * b c*` becomes emphasis. Code spans do not take priority over emphasis.
- Block quotes: a paragraph ends at the first line without `>`.
- Lists: items separated by blank lines are one list, but their text is not wrapped in `<p>`.
- Not supported: raw HTML, indented code blocks, underlined (setext) headings, link reference definitions, autolinks and entities. Link titles are dropped.

## Security Conventions

- All text nodes, code spans/blocks, info strings, table cells, link `href`, and image `src`/`alt` are HTML-escaped via single-pass `replaceMany` (`&`, `<`, `>`, `"`, `'`).
- `isSafeUrl` strips all ASCII control/whitespace bytes (`code <= 32`) before scheme extraction, allowing only relative URLs (no scheme before `/`, `?`, `#`) and `http:`, `https:`, `mailto:`, `tel:`. All other schemes (including `javascript:`, `java\tscript:`, `data:`, `vbscript:`, `file:`) are rejected and replaced with `""` by `sanitizeUrl`.

## Validation

```bash
ailang check --package .
ailang check --strict-bytecode ast.ail
ailang check --strict-bytecode parser.ail
ailang check --strict-bytecode render.ail
ailang test --package .
ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [CommonMark specification](https://spec.commonmark.org/0.31.2/) 0.31.2 | specification | Block and inline rules for the supported subset, and node names | John MacFarlane | [CC-BY-SA-4.0 (text)](https://github.com/commonmark/commonmark-spec/blob/0.31.2/LICENSE) |
| [GitHub Flavored Markdown specification](https://github.github.com/gfm/) 0.29-gfm | specification | Pipe tables | GitHub, Inc.; John MacFarlane (CommonMark) | [CC-BY-SA-4.0 (text)](https://github.github.com/gfm/) |
| [markdown-it-py](https://github.com/executablebooks/markdown-it-py) 4.4.0 | general inspiration | Parse to nodes, then render | Chris Sewell; ExecutableBookProject; Vitaly Puzrin, Alex Kocharin (markdown-it) | [MIT](https://github.com/executablebooks/markdown-it-py/blob/v4.4.0/LICENSE) |
| [commonmark (R)](https://cran.r-project.org/package=commonmark) 2.0.0 | general inspiration | Parse to nodes, then render | Jeroen Ooms; John MacFarlane (cmark) | [BSD-2-Clause](https://cran.r-project.org/package=commonmark) |

Publications and standards:

- MacFarlane, J. (2024). CommonMark Spec, version 0.31.2. <https://spec.commonmark.org/0.31.2/> — Rules for headings, fences, quotes, lists, code spans, links.

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/markdown) holds the same list for programs.
