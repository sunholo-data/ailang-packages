# sunholo/toml

Read TOML configuration, inspect typed values and serialize them as TOML or JSON.
This package is pure and requires no effects.

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/toml" = { path = "../ailang-packages/packages/toml" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/option (Some)
import std/result (Ok)
import pkg/sunholo/toml/parser (parse)
import pkg/sunholo/toml/types (getPath, TInt)

test "find a setting inside a table" {
  match parse("[server]\nport = 8080\n") {
    Ok(doc) => match getPath(doc, ["server", "port"]) {
      Some(TInt(8080)) => true,
      _ => false
    },
    _ => false
  }
}
```

The `parser` module reports syntax errors with a line and column. Use
`types.getPath` to navigate a parsed document and `format.stringify`
or `format.toJsonString` to serialize it.

See [AGENT.md](AGENT.md) for the full guide.
