# sunholo/mcp_oauth

OAuth 2.1 authorization server for `ailang serve-api` MCP services: PKCE S256,
CIMD clients, pre-registered confidential clients, optional RFC 7591 dynamic
client registration (DCR), rotating or stable refresh tokens, and RFC 7009
revocation. Pure protocol rules live in `core` and `clients`; `flow` and `cimd`
require storage, network, and crypto effects (`[effects] max = ["Net", "Clock", "Rand", "IO", "FS", "Env", "Declassify", "SharedMem"]`).

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/mcp_oauth" = { path = "../ailang-packages/packages/mcp-oauth" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/string (contains)
import pkg/sunholo/mcp_oauth/core (asMetadataFor, defaultClientConfig, pkceOk, redirectOk, s256)

test "verify PKCE S256, redirect matching and server metadata" {
  let verifier = "dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk";
  let cfg = { defaultClientConfig() | confidential: true, revocation: true };
  let meta = asMetadataFor("https://mcp.example.com", cfg);
  pkceOk(verifier, s256(verifier)) &&
  redirectOk("http://127.0.0.1:49152/cb", ["http://127.0.0.1/cb"]) &&
  contains(meta, "revocation_endpoint")
}
```

Use `core` for Z3-verified PKCE/redirect/CIMD/metadata rules, `flow`
(`beginAuthorizeFor`, `completeLogin`, `tokenRequest`, `revokeRequest`,
`registerClientDcr`, `createClient`) with your `Hooks`, `cimd` (`fetchClient`,
`validateClientDoc`) for CIMD documents, and `clients` (`trustedCallerIp`,
`validateDcr`) for client storage and DCR validation.

See [AGENT.md](AGENT.md) for the full guide.
