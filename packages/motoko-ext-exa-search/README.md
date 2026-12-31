# sunholo/motoko_ext_exa_search

Search the web and fetch pages from Motoko through Exa’s MCP server. The package
effect ceiling is `Process`, `FS`, `Env`.

With `ailang-packages` checked out beside your project, add these dependencies
to your `ailang.toml`.

```toml
[dependencies]
"sunholo/motoko_ext_abi" = { path = "../ailang-packages/packages/motoko-ext-abi" }
"sunholo/motoko_ext_exa_search" = { path = "../ailang-packages/packages/motoko-ext-exa-search" }
```

Save this as `example_test.ail`, replacing `demo/app` with your package name.
Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import pkg/sunholo/motoko_ext_exa_search/types (tool_filter)

test "check the remote tool names without contacting Exa" {
  match tool_filter() {
    ["web_search_exa", "web_fetch_exa"] => true,
    _ => false
  }
}
```

`types.tool_mappings` maps the Motoko names `ExaSearch` and `ExaFetch` to the
server names above. `register.register_with_config` reads `EXA_TIMEOUT_MS` and
`EXA_MAX_OUTPUT_CHARS`. `exa_search.on_tool_handle` dispatches live requests
through the MCP bridge, which uses `EXA_API_KEY` for authentication.
