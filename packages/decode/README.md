# sunholo/decode

Validate JSON fields and collect errors with paths back to the input.
This package is pure and requires no effects.

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/decode" = { path = "../ailang-packages/packages/decode" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/json (decode)
import std/result (Ok)
import pkg/sunholo/decode/decode (field, decodeExactInt)

test "read an integer quantity" {
  match decode("{\"quantity\":12}") {
    Ok(item) => field("quantity", decodeExactInt, item) == Ok(12),
    _ => false
  }
}
```

The `decode` module works on parsed JSON values. Use `optionalField` for
fields that may be absent, `combine2` to collect errors from two fields and
`formatErrors` to display them.

See [AGENT.md](AGENT.md) for the full guide.
