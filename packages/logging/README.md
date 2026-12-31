# sunholo/logging

Emit structured JSON logs (`INFO`, `WARNING`, `ERROR`, `DEBUG`) and non-fatal
assertions via AILANG's `Debug` ghost effect. No `[effects].max` declaration or
`--caps Debug` flag is needed; callers keep pure signatures, `--log-level`
filters output, and `--release` erases calls at zero cost.

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/logging" = { path = "../ailang-packages/packages/logging" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/json (jnum, js, kv)
import pkg/sunholo/logging/logger (info, infoWith, verify)

test "log structured fields without adding an effect to the caller" {
  let _ = info("Starting batch");
  let _ = infoWith("Request handled", [kv("status", jnum(200.0)), kv("path", js("/health"))]);
  let _ = verify(true, "health check passed");
  true
}
```

The `logger` module exports `info`, `warn`, `err`, `trace`, their structured
field variants (`infoWith`, `warnWith`, `errWith`, `traceWith`), `withContext`,
and `verify`.

See [AGENT.md](AGENT.md) for the full guide.
