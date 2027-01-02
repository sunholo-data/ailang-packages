# sunholo/motoko_ext_compaction_ai

Summarize older messages when Motoko’s context fills up and keep recent messages
intact. The package effect ceiling is `AI`, `IO`, `Process`, `FS`, `Env`, `Net`,
`SharedMem`, `Clock`, `Stream`.

With `ailang-packages` checked out beside your project, add these dependencies
to your `ailang.toml`.

```toml
[dependencies]
"sunholo/motoko_ext_abi" = { path = "../ailang-packages/packages/motoko-ext-abi" }
"sunholo/motoko_ext_compaction_ai" = { path = "../ailang-packages/packages/motoko-ext-compaction-ai" }
```

Save this as `example_test.ail`, replacing `demo/app` with your package name.
Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import pkg/sunholo/motoko_ext_compaction_ai/types (default_config)

test "check when automatic summarization starts" {
  let cfg = default_config();
  cfg.threshold_pct == 75 && cfg.keep_recent == 6
}
```

`register.register_with_config` installs the pre-step hook.
`compaction_ai.compact_with_ai` uses `summarize_with_ai` for the older messages.
At 90% usage or above, it halves the configured number of recent messages to keep.
