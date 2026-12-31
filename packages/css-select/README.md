# sunholo/css_select

Find nodes in trees from `std/html` or `std/xml` using CSS selectors.
This package is pure and requires no effects.

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/css_select" = { path = "../ailang-packages/packages/css-select" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/html (parse)
import std/list (length)
import std/result (Ok)
import pkg/sunholo/css_select/css_select (parseSelector, selectAll)

test "count only direct children with the requested class" {
  let html = "<ul><li class='new'>A</li><li>B</li></ul>";
  match (parse(html), parseSelector("ul > li.new")) {
    (Ok(doc), Ok(sel)) => length(selectAll(sel, doc)) == 1,
    _ => false
  }
}
```

The `css_select` module lets you reuse a parsed selector across documents.
Use `selectFirst` for an optional single result or `selectAll` for a list.

See [AGENT.md](AGENT.md) for the full guide.
