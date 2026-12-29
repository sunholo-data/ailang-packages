# sunholo/anthropic_messages

Claude's Messages API. Use it when `std/ai` is not enough: here replies and tool arguments stream, the conversation is
cached, and hidden reasoning is kept between steps. For Claude 4.6 and later; Haiku 4.5 and older refuse the request.

## Modules

- `sunholo/anthropic_messages/transport`: `ask(route, request, hear)`. Effects: `AI`, and those of `hear` (no `Env`, `Stream`, or `SharedMem` needed; sends only protocol headers, leaves auth/origin/budget/replay/OTLP to host).
- `sunholo/anthropic_messages/client`: `ask(server, request, hear)`. Effects: `Stream`, and those of `hear`.
- `sunholo/anthropic_messages/wire` (pure): `request`, `finished`, `refused`, `pieceOf`, and the types `Finished`,
  `Native`, `Piece`, `Trouble`.

## Use

```ailang
import pkg/sunholo/anthropic_messages/client (ask)
import pkg/sunholo/anthropic_messages/wire (Piece, Text)

match ask({ url: "https://api.anthropic.com/v1", key: key }, { model: "claude-haiku-5-5", effort: "", messages: messages, native: [], tools: [] }, hear) {
  Ok(r) => r.content,
  Err(t) => t.why
}
```

Run with `--caps Stream --stream-allow-domains api.anthropic.com`.

## Rules

- **Tools:** answer every call in `r.calls` with a message of role `tool` and the call's id, or the next request is refused.
  `arguments` can be broken JSON, because it streams unchecked: answer such a call with an error.
- **Reasoning:** after a step with calls, add `{ call: firstCall.id, items: r.native }` to `native` and send it with later
  requests. Without it the model thinks the step through again, which costs more.
- **Shortened history:** Claude ties its reasoning to the exact history before it. If you change that history, the
  reasoning after the change is left out and the request still works. Otherwise only add to the end, which also keeps the cache.
- **Errors:** `ask` never tries again by itself. `Trouble.retryable` says whether waiting could help. A request Claude
  declines is a `Trouble` too.
- **Tokens:** `tokensOut` leaves out `thinking`; both are billed as output. `cached` is part of `tokensIn`.
- One call at a time in a process. To be able to stop a call at any moment, run it in a process of its own.
- `finish` is `stop`, `tool_calls`, or `length` when the reply was cut off, at 64,000 tokens or a full context. `calls` is
  then empty.
- Pictures in `media` are not sent.

## With sunholo/openai_responses

`Server`, `Native`, `Finished` and `Trouble` have the same fields in both. `Request` has no `cacheKey` here, and each package
has its own `Piece`. `sunholo/harness_starter` uses both.
