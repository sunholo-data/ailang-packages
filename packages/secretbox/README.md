# sunholo/secretbox

Encrypt and authenticate payloads with AES-256-GCM envelopes (`sbx1.` base64url
and hex wire formats) and derive keys with HKDF-SHA256 or PBKDF2-HMAC-SHA256
using explicit nonces and associated data. This package is pure and requires no
effects (`[effects] max = []`).

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/secretbox" = { path = "../ailang-packages/packages/secretbox" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/bytes (fromString)
import std/result (Ok)
import pkg/sunholo/secretbox/secretbox (decodeBox, encodeBox, openString, sealString)

test "seal, encode, decode and open a string box" {
  let key = fromString("0123456789abcdef0123456789abcdef");
  let nonce = fromString("unique-12b!!");
  match sealString(key, nonce, "top secret", "tenant:1") {
    Ok(box) => match encodeBox(box) {
      Ok(wire) => match decodeBox(wire) {
        Ok(parsed) => openString(key, parsed, "tenant:1") == Ok("top secret"),
        _ => false
      },
      _ => false
    },
    _ => false
  }
}
```

The `secretbox` module exports `seal`/`open`, `sealString`/`openString`,
`encodeBox`/`decodeBox`, `encodeBoxHex`/`decodeBoxHex`, `deriveSubkey`,
`derivePasswordKey`, `derivePasswordKeyBytes`, and `formatBoxError`.

See [AGENT.md](AGENT.md) for the full guide.
