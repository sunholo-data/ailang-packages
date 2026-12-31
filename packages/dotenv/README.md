# sunholo/dotenv

Parse .env and INI text without reading files or changing the process environment.
This package is pure and requires no effects.

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/dotenv" = { path = "../ailang-packages/packages/dotenv" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/result (Ok)
import pkg/sunholo/dotenv/dotenv (parseDotenv)

test "keep a quoted hash in the value" {
  parseDotenv("export LABEL='batch #2'\n") == Ok([("LABEL", "batch #2")])
}
```

The `dotenv` module returns pairs from `parseDotenv` and a map from
`parseDotenvMap`. Use `formatDotenv` to write pairs back to text and
`ini.parseIni` for sectioned configuration.

See [AGENT.md](AGENT.md) for the full guide.
