# sunholo/jwt_sign

Sign and strictly verify RFC 7515/7519/8037 JSON Web Tokens with `HS256`,
`HS512`, or `EdDSA` (Ed25519), explicit algorithm pinning, constant-time MAC
checks, and explicit `nowSec` clock validation. This package is pure and
requires no effects (`[effects] max = []`).

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/jwt_sign" = { path = "../ailang-packages/packages/jwt-sign" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/bytes (fromString)
import std/json (getString, jnum, jo, js, kv)
import std/option (Some)
import std/result (Ok)
import pkg/sunholo/jwt_sign/jwt_sign (signHs256, verifyHs256)

test "sign and verify an HS256 token before expiry" {
  let key = fromString("0123456789abcdef0123456789abcdef");
  let claims = jo([kv("sub", js("user-42")), kv("exp", jnum(1700003600.0))]);
  match signHs256(key, claims) {
    Ok(token) => match verifyHs256(key, token, 1700000000) {
      Ok(v) => getString(v.claims, "sub") == Some("user-42"),
      _ => false
    },
    _ => false
  }
}
```

The `jwt_sign` module exports `signHs256`/`verifyHs256`,
`signHs512`/`verifyHs512`, `signEdDsa`/`verifyEdDsa`, canonical unpadded
`base64UrlEncode`/`base64UrlDecode`, and `formatJwtError`.

See [AGENT.md](AGENT.md) for the full guide.
