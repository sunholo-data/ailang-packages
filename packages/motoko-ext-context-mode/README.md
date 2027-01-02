# sunholo/motoko_ext_context_mode

Use Motoko’s context-mode tools to execute commands, index their output and search
it later. The package effect ceiling is `IO`, `Process`, `FS`, `Env`, `SharedMem`,
`Clock`, `SharedIndex`.

With `ailang-packages` checked out beside your project, add these dependencies
to your `ailang.toml`.

```toml
[dependencies]
"sunholo/motoko_ext_abi" = { path = "../ailang-packages/packages/motoko-ext-abi" }
"sunholo/motoko_ext_context_mode" = { path = "../ailang-packages/packages/motoko-ext-context-mode" }
```

Save this as `example_test.ail`, replacing `demo/app` with your package name.
Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import pkg/sunholo/motoko_ext_context_mode/compress (compress_output)

test "collapse repeated log lines" {
  let log = "wait\nwait\nwait\nwait\ndone";
  compress_output(log, 100) == "wait\n(repeated 4x)\ndone"
}
```

`compress.compress_output` accepts a nonnegative character limit and works
offline. `context_mode.provided_tools` lists the advertised names, and
`canonical_tool_name` resolves aliases such as `ctx_search` to `CtxSearch`. Live
calls use the bridge in `exec`.
