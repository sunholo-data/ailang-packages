# sunholo/markdown

Pure CommonMark-subset AST parser, XSS-safe HTML renderer, and plain-text extractor. Zero external package dependencies and zero effects (`[effects] max = []`).

## Modules

- `sunholo/markdown/ast` — `Block` (`Heading`, `Paragraph`, `CodeBlock`, `BlockQuote`, `BulletList`, `OrderedList`, `ThematicBreak`, `Table`), `Inline` (`Text`, `Strong`, `Emph`, `Code`, `Link`, `Image`, `SoftBreak`, `HardBreak`), `TableCell`, `TableRow`, `isValidHeadingLevel`, `clampHeadingLevel`, `blockKind`, `inlineKind`.
- `sunholo/markdown/parser` — `parse(md)`, `parseInlines(s)`.
- `sunholo/markdown/render` — `escapeHtml`, `isSafeUrl`, `sanitizeUrl`, `toHtml`, `toPlainText`, `renderHtml`.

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

## Credits & Inspiration

Block/inline AST parser and renderer inspired by `markdown-it-py`, R `commonmark`, and the CommonMark specification, extended with XSS-safe HTML escaping and URL scheme sanitization.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
