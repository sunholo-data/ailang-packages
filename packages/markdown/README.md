# sunholo/markdown

Parse a subset of CommonMark into blocks and render HTML or plain text.
This package is pure and requires no effects.

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/markdown" = { path = "../ailang-packages/packages/markdown" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/string (contains)
import pkg/sunholo/markdown/render (renderHtml)

test "escape an ampersand in a heading" {
  contains(renderHtml("# Salt & pepper"), "<h1>Salt &amp; pepper</h1>")
}
```

Use `parser.parse` to inspect the `Block` and `Inline` values defined in
`ast`. Pass the blocks to `render.toHtml` or `render.toPlainText`.
`renderHtml` combines parsing and HTML rendering in one call.

See [AGENT.md](AGENT.md) for the full guide.
