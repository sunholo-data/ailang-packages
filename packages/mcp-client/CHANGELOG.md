# Changelog — sunholo/mcp_client

## 0.3.0

- feature: `connectWith` and `encodeInitializeWith` tell the server what your program can do, such as show MCP Apps.

## 0.2.0

- feature: `request` sends any method in an open session, such as `resources/read`, and gives the result as JSON.

## 0.1.0

- feature: first release. MCP Streamable-HTTP client over std/net: `connect`
  (initialize + notifications/initialized, Mcp-Session-Id echo, negotiated
  MCP-Protocol-Version on later requests), `listTools`/`listToolsAfter`,
  `callTool` with Json arguments. JSON and SSE (`text/event-stream`) response
  bodies. `Result[_, McpError]` separates transport, HTTP/auth (401/403),
  JSON-RPC error, decode and protocol failures; `isError: true` tool results are
  `Ok(ToolError(..))`. Bearer token typed `string<secret>` and redacted from every
  error text. Pure JSON-RPC and SSE layers with contracts, inline tests and unit
  tests; integration checks against `ailang serve-api --mcp-http`, a strict
  stateful stub, and AILANG World (unauthenticated half; authenticated half
  gated on `WORLD_SESSION`).
