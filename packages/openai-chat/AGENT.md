# sunholo/openai_chat

OpenAI-compatible `/chat/completions` wire codec and streaming client over `std/ai/transport` (`! {AI}`).
Supports `OpenAI`, `OpenRouter`, `DeepSeek`, and `OllamaV1` dialects without holding raw API keys (`Env`),
network sockets (`Stream`), or mutable state (`SharedMem`).

## Modules

- `sunholo/openai_chat/client`: `ask(route, request, hear) -> Result[Finished, Trouble] ! {AI, e}`.
- `sunholo/openai_chat/wire` (pure, `! {}`): `request`, `foldChunk`, `finishStream`, `finishedResponse`,
  `parseHermesToolCalls`, `refused`, `pieceOf`, `isDone`, `emptyStream`, `defaultPath`, `dialectName`, and the types
  `Dialect`, `Finished`, `Native`, `Piece`, `StreamState`, `StreamToolAcc`, `Trouble`.

## Use

```ailang
import pkg/sunholo/openai_chat/client (ask)
import pkg/sunholo/openai_chat/wire (OpenRouter, Piece)

match ask(
  "openrouter",
  {
    model: "deepseek/deepseek-r1",
    dialect: OpenRouter,
    effort: "medium",
    providerRouting: "",
    path: "",
    headers: [],
    messages: messages,
    native: [],
    tools: []
  },
  hear
) {
  Ok(r) => r.content,
  Err(t) => t.why
}
```

Run with `--caps AI` (no `Env`, `Stream`, or `SharedMem` required). Pass `route = ""` to use the primary `--ai` handler.

## Rules

- **Dialects:**
  - `OpenAI`: emits `reasoning_effort` (mapping `"off"` -> `"none"`).
  - `OpenRouter`: emits `reasoning: { effort }` + `include_reasoning: true`, and optional top-level `provider` routing JSON (`providerRouting`).
  - `DeepSeek`: emits `reasoning_effort` and preserves `reasoning_content` via `Native` replay across tool turns.
  - `OllamaV1`: emits `reasoning_effort`, preserves `reasoning`, and recovers Hermes `<tool_call>{...}</tool_call>` blocks inside content or reasoning when native `tool_calls` is empty.
- **Tokens:** `tokensOut` excludes `thinking` (clamped `>= 0`). `cached` is part of `tokensIn`. `client.ask` calls `std/ai/transport.reportUsage` on success (0 extra budget units).
- **Budgets:** `client.ask` charges 1 `AI` budget unit via `postSseFold`.
- **Errors:** `ask` never retries automatically; inspect `Trouble.retryable`.
