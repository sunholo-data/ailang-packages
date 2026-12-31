# sunholo/table_fmt

Render headers and rows of strings as Markdown, ASCII, Unicode boxes, plain
text, HTML or LaTeX. This package is pure and requires no effects.

With `ailang-packages` next to your project, add the following to `ailang.toml`.

```toml
[dependencies]
"sunholo/table_fmt" = { path = "../ailang-packages/packages/table-fmt" }
```

Save the example as `example_test.ail` in your project root. Replace `demo/charts`
with your package name, then run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/charts/example_test

import std/string (contains)
import pkg/sunholo/table_fmt/render (renderHtml)

test "escape special characters in table cells" {
  let html = renderHtml(["Department"], [["R&D"]]);
  contains(html, "R&amp;D")
}
```

The `render` module defaults to Markdown with `renderTable`. Pass options from
`types` to `renderTableWith` for column alignment, padding and missing cells.
The `escape` module also exposes the individual escaping functions.

See [AGENT.md](AGENT.md) for the full guide.
