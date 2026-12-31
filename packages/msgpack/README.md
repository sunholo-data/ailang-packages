# sunholo/msgpack

Encode and decode MessagePack values in memory as bytes or hexadecimal strings.
This package is pure and requires no effects.

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/msgpack" = { path = "../ailang-packages/packages/msgpack" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/result (Ok)
import pkg/sunholo/msgpack/types (MpArray, MpStr, MpInt, valueEquals)
import pkg/sunholo/msgpack/codec (encode, decode)

test "round-trip a mixed array" {
  let row = MpArray([MpStr("apples"), MpInt(7)]);
  match decode(encode(row)) {
    Ok(value) => valueEquals(value, row),
    _ => false
  }
}
```

The `types` module defines values and errors. In `codec`, `decode` rejects
trailing bytes. Use `decodeAt` to read from an offset, or `toHex` and
`fromHex` for text fixtures.

See [AGENT.md](AGENT.md) for the full guide.
