# sunholo/mcp_client

Call MCP servers over Streamable HTTP (`initialize`, `tools/list`, `tools/call`,
and arbitrary JSON-RPC methods) with JSON and SSE response parsing, session-id
echo, `string<secret>` Bearer auth, and typed `McpError`s. Exported pure codecs
require no effects and `client` requires `Net` (`[effects] max = ["Net", "IO", "Env"]`,
with `IO`/`Env` used only by package integration programs).

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/mcp_client" = { path = "../ailang-packages/packages/mcp-client" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/result (Ok)
import pkg/sunholo/mcp_client/jsonrpc (decodeToolResult, extractResponse, toolText)

test "decode a tool call response from a JSON-RPC payload" {
  let body = "{\"jsonrpc\":\"2.0\",\"id\":1,\"result\":{\"content\":[{\"type\":\"text\",\"text\":\"ok\"}]}}";
  match extractResponse("application/json", body, 1) {
    Ok(res) => match decodeToolResult(res) {
      Ok(tr) => toolText(tr) == "ok",
      _ => false
    },
    _ => false
  }
}
```

Use `client` (`newConfig`, `withBearer`, `withHeader`, `connect`, `listTools`,
`listToolsAfter`, `callTool`, `request`) for live MCP sessions, `jsonrpc` for
pure JSON-RPC encoding/decoding and error formatting, and `sse` (`parseSse`,
`sseDataPayloads`) for Server-Sent Events parsing.

See [AGENT.md](AGENT.md) for the full guide.
