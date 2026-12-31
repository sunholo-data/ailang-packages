# sunholo/template

Render a subset of Mustache and Jinja syntax with HTML escaping by default.
This package is pure and requires no effects.

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/template" = { path = "../ailang-packages/packages/template" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/map (fromList)
import std/result (Ok)
import pkg/sunholo/template/types (TStr)
import pkg/sunholo/template/render (renderString)

test "escape text before inserting it into HTML" {
  let ctx = fromList([("title", TStr("Arts & crafts"))]);
  renderString("<h1>{{title}}</h1>", ctx) == Ok("<h1>Arts &amp; crafts</h1>")
}
```

For repeated use, call `parser.parse` once and pass the template to
`render.render` with different maps of `types.TplValue`. Triple braces
(`{{{title}}}`) insert raw text, so reserve them for trusted HTML.

See [AGENT.md](AGENT.md) for the full guide.
