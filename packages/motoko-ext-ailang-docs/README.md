# sunholo/motoko_ext_ailang_docs

Give Motoko access to AILANG documentation, standard library search and examples
through the AILANG MCP server. The package effect ceiling is `Process`, `FS`,
`Env`.

With `ailang-packages` checked out beside your project, add these dependencies
to your `ailang.toml`.

```toml
[dependencies]
"sunholo/motoko_ext_abi" = { path = "../ailang-packages/packages/motoko-ext-abi" }
"sunholo/motoko_ext_ailang_docs" = { path = "../ailang-packages/packages/motoko-ext-ailang-docs" }
```

Save this as `example_test.ail`, replacing `demo/app` with your package name.
Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import pkg/sunholo/motoko_ext_ailang_docs/types (mcp_config)

test "limit a docs lookup to five seconds and 2000 characters" {
  let cfg = mcp_config(5000, 2000);
  cfg.timeout_ms == 5000 && cfg.max_output_chars == 2000
}
```

`register.register_with_config` builds the extension. `ailang_docs.make_hooks`
advertises tools only when the working directory contains `ailang.toml`. Use
`types.tool_filter` to inspect server tool names and `prompts.build_prompt_patch`
for task-specific guidance.
