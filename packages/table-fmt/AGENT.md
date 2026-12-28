# sunholo/table_fmt

Pure Layer 2 multi-format table renderer (`tabulate` + R `gt` core) with zero external package dependencies (`[effects] max = []`).

## Install & Import

```ailang
import pkg/sunholo/table_fmt/types (
  TableAlign, AlignLeft, AlignCenter, AlignRight,
  TableStyle, Markdown, Ascii, UnicodeBox, Simple, Html, Latex,
  RenderOptions, defaultRenderOptions, alignFor
)
import pkg/sunholo/table_fmt/escape (
  escapeHtml, escapeLatex, escapeMarkdown
)
import pkg/sunholo/table_fmt/render (
  padCell, columnWidths,
  renderTable, renderTableWith,
  renderMarkdown, renderAscii, renderUnicodeBox, renderSimple,
  renderHtml, renderLatex
)
```

Use record-update syntax to customize options:

```ailang
let opts = { defaultRenderOptions() |
  style: Markdown,
  alignments: [AlignLeft, AlignRight, AlignCenter]
};
let md = renderTableWith(opts, ["Name", "Age", "City"], [["Alice", "30", "Paris"]]);
```

## Public API

### `sunholo/table_fmt/types`

- `type TableAlign = AlignLeft | AlignCenter | AlignRight`
- `type TableStyle = Markdown | Ascii | UnicodeBox | Simple | Html | Latex`
- `type RenderOptions = { style, alignments, defaultAlign, padding, missingCell, showHeader, htmlClass, latexCaption, latexLabel, markdownPad }`
- `defaultRenderOptions() -> RenderOptions ! {}` — `Markdown`, `AlignLeft`, `padding: 1`, `missingCell: ""`, `showHeader: true`, `markdownPad: true`.
- `alignFor(opts: RenderOptions, colIdx: int) -> TableAlign ! {}` — returns `alignments[colIdx]` or `defaultAlign`.

### `sunholo/table_fmt/escape`

- `escapeHtml(s: string) -> string ! {}` — single-pass escape for `&`, `<`, `>`, `"`, `'`.
- `escapeLatex(s: string) -> string ! {}` — single-pass escape for `\`, `&`, `%`, `$`, `#`, `_`, `{`, `}`, `~`, `^`.
- `escapeMarkdown(s: string) -> string ! {}` — escapes `|` as `\|` and collapses `\r\n` / `\n` / `\r` to single spaces.

### `sunholo/table_fmt/render`

- `padCell(text: string, width: int, align: TableAlign) -> string ! {}`
- `columnWidths(headers: [string], rows: [[string]], showHeader: bool, missingCell: string) -> [int] ! {}`
- `renderTable(headers: [string], rows: [[string]]) -> string ! {}` — renders with `defaultRenderOptions()` (`Markdown`).
- `renderTableWith(opts: RenderOptions, headers: [string], rows: [[string]]) -> string ! {}`
- `renderMarkdown(headers: [string], rows: [[string]]) -> string ! {}`
- `renderAscii(headers: [string], rows: [[string]]) -> string ! {}`
- `renderUnicodeBox(headers: [string], rows: [[string]]) -> string ! {}`
- `renderSimple(headers: [string], rows: [[string]]) -> string ! {}`
- `renderHtml(headers: [string], rows: [[string]]) -> string ! {}`
- `renderLatex(headers: [string], rows: [[string]]) -> string ! {}`

## Effects & Limitations

- `[effects] max = []` — 100% pure, zero external dependencies.
- Width calculation uses Unicode code point counts (`std/string.length`), not East Asian display widths or ANSI escape stripping.
- Markdown cells escape `|` and collapse newlines; `Markdown` separator rows are always at least 3 characters wide (`---`, `--:`, `:---:`/`:-:`) to satisfy GFM.
- Negative `padding` values are clamped to `0`.
- `Html` omits redundant `style=` attributes on `AlignLeft` cells and emits `style="text-align: center"` / `style="text-align: right"` otherwise.
- `Latex` wraps `tabular` inside `\begin{table}...\end{table}` only when `latexCaption` or `latexLabel` is non-empty.

## Validation

```bash
cd packages/table-fmt
ailang lock
ailang check --package .
ailang check --strict-bytecode types.ail
ailang check --strict-bytecode escape.ail
ailang check --strict-bytecode render.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [GitHub Flavored Markdown specification](https://github.github.com/gfm/) 0.29-gfm | specification | Pipe tables | GitHub, Inc.; John MacFarlane (CommonMark) | [CC-BY-SA-4.0 (text)](https://github.github.com/gfm/) |
| [python-tabulate](https://github.com/astanin/python-tabulate) 0.10.0 | interface modelled on | Set of named plain-text table styles and their layouts | Sergey Astanin and contributors | [MIT](https://github.com/astanin/python-tabulate/blob/v0.10.0/LICENSE) |
| [knitr (R)](https://cran.r-project.org/package=knitr) 1.53 | interface modelled on | One call that renders a table to Markdown, HTML or LaTeX with alignments and a caption | Yihui Xie | [GPL (any version)](https://cran.r-project.org/package=knitr) |

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/table-fmt) holds the same list for programs.
