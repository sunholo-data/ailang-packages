# Changelog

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
