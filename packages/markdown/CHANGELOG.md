# Changelog

## 0.2.0

- **Breaking:** the text of a `CodeBlock` keeps its last line ending: `x = 1` in a fence is now `CodeBlock("", "x = 1\n")`, and the HTML has the line ending too. `toPlainText` still leaves it out.
- Blank lines between list items keep one list. Before, each item became its own list, and numbering started again.
- A link or image whose parentheses hold something other than a destination and a title stays as text. Before, `[map](/city plan)` became a link to `/city` and lost the rest.
- Only an ordered list that starts at 1 interrupts a paragraph, so a line that begins with `1987.` stays in the paragraph.
- Of the CommonMark 0.31.2 examples that need only the listed features, 289 of 409 now match; 0.1.1 matched 265. `AGENT.md` lists the known differences.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: written by hand; no other program was run.
- No behaviour change.

## 0.1.0

Initial release of `sunholo/markdown`:
- AST types and helpers (`sunholo/markdown/ast`): `Block` (`Heading`, `Paragraph`, `CodeBlock`, `BlockQuote`, `BulletList`, `OrderedList`, `ThematicBreak`, `Table`), `Inline` (`Text`, `Strong`, `Emph`, `Code`, `Link`, `Image`, `SoftBreak`, `HardBreak`), `TableCell`, `TableRow`, `isValidHeadingLevel`, `clampHeadingLevel`, `blockKind`, `inlineKind`.
- CommonMark-subset parser (`sunholo/markdown/parser`): `parse`, `parseInlines` covering ATX headings, paragraphs, fenced code blocks (`` ``` `` / `~~~`), block quotes, bullet and ordered lists, thematic breaks, GFM pipe tables, inline emphasis/strong/code/links/images/escapes/soft & hard breaks, and CRLF normalization.
- XSS-safe renderer (`sunholo/markdown/render`): `escapeHtml`, `isSafeUrl`, `sanitizeUrl`, `toHtml`, `toPlainText`, `renderHtml`.
- Frozen oracle tests, XSS/URL-sanitization safety property tests, and pure `_smoke.ail`.
