# sunholo/openai_responses

OpenAI's Responses API. Use it when `std/ai` is not enough: OpenAI's current light models refuse tools on the
older API `std/ai` uses, and here tool arguments also stream and hidden reasoning is kept between steps.

## Modules

- `sunholo/openai_responses/transport`: `ask(route, request, hear)`. Effects: `AI`, and those of `hear` (no `Env`, `Stream`, or `SharedMem` needed; host owns key, origin confinement, budget, replay, and OTLP usage reporting).
- `sunholo/openai_responses/client`: `ask(server, request, hear)`. Effects: `Stream`, and those of `hear`.
- `sunholo/openai_responses/wire` (pure): `request`, `finished`, `refused`, `pieceOf`, and the types `Finished`,
  `Native`, `Piece`, `Trouble`.

## Use

```ailang
import pkg/sunholo/openai_responses/client (ask)
import pkg/sunholo/openai_responses/wire (Piece, Text)

match ask({ url: "https://api.openai.com/v1", key: key }, { model: model, effort: "", cacheKey: "my-app", messages: messages, native: [], tools: [] }, hear) {
  Ok(r) => r.content,
  Err(t) => t.why
}
```

Run with `--caps Stream --stream-allow-domains api.openai.com`.

## Rules

- **Tools:** answer every call in `r.calls` with a message of role `tool` and the call's id, or the next request is refused.
- **Reasoning:** after a step with calls, add `{ call: firstCall.id, items: r.native }` to `native` and send it with later
  requests. Without it the model thinks the step through again, which costs more.
- **Errors:** `ask` never tries again by itself. `Trouble.retryable` says whether waiting could help.
- **Tokens:** `tokensOut` leaves out `thinking`; both are billed as output. `cached` is part of `tokensIn`.
- One call at a time in a process. To be able to stop a call at any moment, run it in a process of its own.
- `finish` is `stop`, `tool_calls`, or `length` when the reply was cut off.
