# sunholo/mcp_client

## When to use this package
Use it when an AILANG program must call tools on an MCP server over
**Streamable HTTP** (a POST endpoint such as `http://127.0.0.1:7644/mcp/`),
for example AILANG World's tools or an `ailang serve-api --mcp-http` service.
It covers `initialize`, `notifications/initialized`, `tools/list` and
`tools/call`. It does not cover stdio servers, server-side MCP, resources,
prompts, sampling or elicitation.

## Quick start
```ailang
import std/env (getEnvOr)
import std/json (jo, kv, js)
import std/result (Ok, Err)
import pkg/sunholo/mcp_client/client (newConfig, withBearer, connect, listTools, callTool)
import pkg/sunholo/mcp_client/jsonrpc (ToolOk, ToolError, AuthError, toolNames, toolText, describeError)

export func main() -> () ! {IO, Net, Env} {
  let cfg = withBearer(newConfig("http://127.0.0.1:7644/mcp/"), getEnvOr("WORLD_SESSION", ""))
  match connect(cfg) {
    Err(AuthError(status, _)) => println("refused: HTTP ${show(status)}"),
    Err(e) => println(describeError(e)),
    Ok(s) => {
      match listTools(s, 1) {
        Ok(page) => println(show(toolNames(page))),
        Err(e) => println(describeError(e))
      }
      match callTool(s, 2, "workspace-exec", jo([kv("command", js("ls"))])) {
        Ok(ToolOk(out)) => println(toolText(ToolOk(out))),
        Ok(ToolError(out)) => println("tool failed: ${toolText(ToolError(out))}"),
        Err(e) => println(describeError(e))
      }
    }
  }
}
```
Run a loopback server with
`ailang run --caps IO,Net,Env --net-allow-http --net-allow-localhost --entry main app.ail`.
Without both `--net-allow-*` flags std/net refuses `http://127.0.0.1` and you get
`TransportError("E_NET_PROTOCOL_BLOCKED ...")`.

## Modules and API

### `sunholo/mcp_client/client` (`! {Net}`)
| Function | Signature |
|---|---|
| `newConfig` | `(url: string) -> McpConfig` |
| `withBearer` | `(McpConfig, token: string<secret>) -> McpConfig` (sends `Authorization: Bearer <token>`) |
| `withHeader` | `(McpConfig, name: string, value: string) -> McpConfig` |
| `withClientInfo` | `(McpConfig, name: string, version: string) -> McpConfig` |
| `connect` | `(McpConfig) -> Result[McpSession, McpError] ! {Net @limit=2}` |
| `listTools` | `(McpSession, id: int) -> Result[ToolsPage, McpError] ! {Net @limit=1}` |
| `listToolsAfter` | `(McpSession, id: int, cursor: string) -> Result[ToolsPage, McpError] ! {Net @limit=1}` |
| `callTool` | `(McpSession, id: int, name: string, args: Json) -> Result[ToolResult, McpError] ! {Net @limit=1}` |

`McpConfig = { url, bearer: Option[string<secret>], headers: [Header], clientName, clientVersion }`.
`McpSession = { config, sessionId: Option[string], protocolVersion, serverInfo: Json, capabilities: Json, instructions: Option[string] }`.

### `sunholo/mcp_client/jsonrpc` (pure)
Types: `McpError`, `ContentItem = TextItem(string) | RawItem(Json)`,
`ToolOutput = { content, structuredContent: Option[Json] }`,
`ToolResult = ToolOk(ToolOutput) | ToolError(ToolOutput)`,
`ToolInfo = { name, title, description, inputSchema: Json, raw: Json }`,
`ToolsPage = { tools, nextCursor: Option[string] }`, `InitInfo`, `Header`, `StatusClass`.
Encoders: `encodeInitialize`, `encodeInitialized`, `encodeToolsList`, `encodeToolsCall`,
`requestJson`, `notificationJson`. Decoders: `parseResponseText`, `responseFromSse`,
`extractResponse(contentType, body, id)`, `responseResult`, `decodeInitResult`,
`decodeToolsPage`, `decodeToolInfo`, `decodeToolResult`, `decodeContentItem`.
HTTP helpers: `classifyStatus`, `statusError`, `requestHeaders`, `findHeader`,
`redact`, `excerpt`. Result helpers: `isToolError`, `toolOutput`, `toolText`,
`toolNames`, `hasTool`, `describeError`, `hasToolsCapability`.

### `sunholo/mcp_client/sse` (pure)
`parseSse(body) -> [SseEvent]`, `sseDataPayloads(body) -> [string]`, `splitField`, `stripOneSpace`.

## Errors: three outcomes kept apart
```
McpError = TransportError(string)        -- DNS, refused, timeout, blocked host
         | AuthError(int, string)        -- HTTP 401 / 403 (status, server body excerpt)
         | HttpError(int, string)        -- any other non-2xx (404 = session expired)
         | RpcError(int, string, Option[Json])  -- JSON-RPC error object: code, message, data
         | DecodeError(string)           -- malformed JSON/SSE, missing required fields
         | ProtocolError(string)         -- unsupported negotiated version, id mismatch, id < 1
```
A tool that ran and failed (`isError: true`) is **`Ok(ToolError(..))`**, not an `Err`.
`isError` absent means success; `isError` present but not a boolean is a `DecodeError`.

## Behaviour
- Every request sends `Content-Type: application/json` and
  `Accept: application/json, text/event-stream`. After initialize it also sends
  `MCP-Protocol-Version` and, when the server issued one, `Mcp-Session-Id`.
  Caller headers with those names are dropped; the protocol values win.
- Responses may be `application/json` or `text/event-stream`. SSE bodies are parsed
  whole (std/net buffers the body); notifications and server requests in the stream
  are skipped and the response with the request's id is returned. Any other
  Content-Type is a `DecodeError`.
- Protocol version requested: `2025-06-18`. Accepted back: `2025-06-18`,
  `2025-03-26`, `2025-11-25`; anything else is a `ProtocolError`.
- **Request ids are the caller's.** `connect` uses id 0; pass a fresh id >= 1 to
  every later call (MCP forbids reusing an id within a session). An id < 1 returns
  `ProtocolError` without sending anything. Tie ids to your loop's step counter.
- `listTools` returns one page; when `nextCursor` is `Some`, call `listToolsAfter`.

## Secrets
- Pass credentials with `withBearer`: the token is typed `string<secret>`, so traces
  record `<redacted:secret>` for every call that carries the config. Checked with
  `--trace-tier deep --emit-trace jsonl` on tests/stub_check.ail: all 9
  `std/net.httpRequest` spans show `<redacted:secret>` arguments; the only places the
  token appeared were the program's own `getEnvOr` read (see below).
  `withHeader` values are not labelled: do not put credentials there.
- The package never prints or logs. Every error text is built from the server's
  body only, bounded to 300 characters, with the token and every `withHeader`
  value replaced by `[redacted]` (a server that echoes the credential is tested).
- Do not `show()` an `McpConfig` or `McpSession`: they hold the token.
- **Reading the token from the environment is traced.** `std/env.getEnv`/`getEnvOr`
  results are recorded in the execution trace even at the default `standard` tier,
  before any label applies. Run with `AILANG_TRACE_VALUES=off` (or `--trace-tier off`)
  when the token comes from `getEnv`.

## Limits
- No per-request timeout: std/net's `httpRequest` has none. The run's
  `--net-timeout` (default 30s) bounds every request; long tools need a larger value.
- The SSE stream is read only after the server closes it: no progress events
  while a tool runs, and a server that sends a request (sampling, elicitation)
  and waits for the reply will time out.
- No session DELETE, no reconnect on a 404 session expiry (re-`connect` instead),
  no stdio transport, no resources/prompts, no batching.

## Validation
- `ailang test --package .` (unit tests in `jsonrpc_test.ail`, `sse_test.ail`),
  `ailang test sse.ail` and `ailang test --allow-skips jsonrpc.ail` (inline tests and
  contract-derived properties; three of those properties have no generator for
  `Option[string]`/`ToolsPage` parameters and never run, which exits 1 without
  `--allow-skips`; the same contracts are Z3-verified).
- `ailang verify jsonrpc.ail`, `ailang verify sse.ail` (Z3).
- `tests/serve_api_check.sh`: real `ailang serve-api --mcp-http` on a free port.
- `tests/stub_check.sh`: strict stateful stub (session id, version header, Accept,
  Bearer, cursors, SSE answer, tool error, JSON-RPC error, 401 echo redaction).
- `tests/world_check.sh`: live AILANG World; the authenticated half runs only when
  `WORLD_SESSION` is set.
