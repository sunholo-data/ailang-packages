# Changelog — sunholo/table_fmt

## 0.1.0

Initial pure Layer 2 release of `sunholo/table_fmt`:

- Types and defaults: `TableAlign` (`AlignLeft`, `AlignCenter`, `AlignRight`), `TableStyle` (`Markdown`, `Ascii`, `UnicodeBox`, `Simple`, `Html`, `Latex`), `RenderOptions`, `defaultRenderOptions`, `alignFor`.
- Single-pass escapers: `escapeHtml` (`&`, `<`, `>`, `"`, `'`), `escapeLatex` (`\`, `&`, `%`, `$`, `#`, `_`, `{`, `}`, `~`, `^`), `escapeMarkdown` (`|`, `\r`, `\n`).
- Layout helpers: `padCell`, `columnWidths`.
- Multi-format renderers: `renderTable`, `renderTableWith`, `renderMarkdown`, `renderAscii`, `renderUnicodeBox`, `renderSimple`, `renderHtml`, `renderLatex`.
- Supports ragged rows (padded with `missingCell`), headerless tables (`showHeader: false`), custom cell padding, HTML class attribute, and LaTeX `\begin{table}` caption/label wrapper.
