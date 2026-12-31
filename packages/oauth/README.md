# sunholo/oauth

Run the provider-agnostic OAuth2 installed-app flow from AILANG: build consent
URLs, read loopback callbacks, exchange authorization codes for refresh tokens,
store ADC-shaped credentials, and exchange refresh tokens for access tokens.
Library functions require `FS` and `Net` (`[effects] max = ["FS", "Net", "IO"]`,
with `IO` used only in `_smoke.ail`).

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/oauth" = { path = "../ailang-packages/packages/oauth" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/json (jo, js, kv)
import std/result (Ok)
import std/string (contains)
import pkg/sunholo/oauth/flow (codeFromQuery, consentUrl, googleConfig)

test "build a consent URL and read the loopback callback code" {
  let cfg = googleConfig(
    "my-client-id",
    "my-client-secret",
    "http://127.0.0.1:8765/",
    "https://www.googleapis.com/auth/gmail.compose",
    "user@example.com"
  );
  let url = consentUrl(cfg);
  contains(url, "access_type=offline") &&
  contains(url, "prompt=consent") &&
  codeFromQuery(jo([kv("code", js("4/0AbCdEf"))])) == Ok("4/0AbCdEf")
}
```

Use `flow` (`googleConfig`, `readInstalledClient`, `consentUrl`,
`codeFromQuery`, `exchangeCode`) for the initial user grant and `token`
(`readCreds`, `writeCreds`, `exchangeRefresh`, `postForm`, `postFormBody`) to
persist and refresh tokens.

See [AGENT.md](AGENT.md) for the full guide.
