# sunholo/config

Load typed configuration from environment variables with multi-error validation
and pure `.env` text parsing. Effects ceiling: `[effects] max = ["Env"]`
(`config/parse` is pure; `config/loader` requires `Env` for environment reads).

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/config" = { path = "../ailang-packages/packages/config" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/map (lookup)
import std/option (Some)
import std/result (Ok)
import pkg/sunholo/config/parse (parseBoolValue, parseDotenvMap, parseIntValue)

test "parse a .env block into typed values" {
  match parseDotenvMap("PORT=8080 # server\nDEBUG=yes\n") {
    Ok(m) => match (lookup(m, "PORT"), lookup(m, "DEBUG")) {
      (Some(p), Some(d)) =>
        parseIntValue("PORT", p) == Ok(8080) &&
        parseBoolValue("DEBUG", d) == Ok(true),
      _ => false
    },
    _ => false
  }
}
```

Use `parse` (`parseIntValue`, `parseFloatValue`, `parseBoolValue`,
`parseEnumValue`, `parseCsvListValue`, `validateAll`, `parseDotenv`,
`parseDotenvMap`) for pure parsing, and `loader` (`requireEnv`, `optionalEnv`,
`requireInt`, `optionalInt`, `requireBool`, `requireEnum`, `requireCsvList`,
`requireAllErrors`) to read from the process environment.

See [AGENT.md](AGENT.md) for the full guide.
