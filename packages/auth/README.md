# sunholo/auth

Validate API keys with constant-time SHA-256 hash comparison and extract bearer
tokens from HTTP `Authorization` headers. This package is pure and requires no
effects (`[effects] max = []`).

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/auth" = { path = "../ailang-packages/packages/auth" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/option (Some)
import pkg/sunholo/auth/keys (hashKey, isValidKeyFormat, validateKeyHash)
import pkg/sunholo/auth/bearer (extractBearer)

test "extract a bearer key and verify its stored hash" {
  let raw = "dp_a1b2c3d4e5f6g7h8i9j0";
  let stored = hashKey(raw);
  match extractBearer("Bearer ${raw}") {
    Some(tok) => isValidKeyFormat("dp_", 16, tok) && validateKeyHash(tok, stored),
    _ => false
  }
}
```

Use `keys` (`hashKey`, `validateKeyHash`, `isValidKeyFormat`) for API key
storage and constant-time checks, and `bearer` (`extractBearer`, `hasBearer`)
for header parsing.

See [AGENT.md](AGENT.md) for the full guide.
