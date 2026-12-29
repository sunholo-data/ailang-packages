# sunholo/gemini_messages

Gemini's Interactions API. Use it when `std/ai` is not enough: here tool arguments stream, and hidden reasoning is kept between steps.

## Modules

- `sunholo/gemini_messages/client`: `ask(server, request, hear)`. Effects: `Stream`, and those of `hear`.
- `sunholo/gemini_messages/vertex`: `open`, for Google Cloud. Effects: `FS`, `Net`, `Env`. Also `address`, `hosts`, `onVertex`, `nameOf` (pure).
- `sunholo/gemini_messages/wire` (pure): `request`, `finished`, `refused`, `pieceOf`, and the types `Finished`, `Native`, `Piece`, `Trouble`.

## Use

```ailang
import pkg/sunholo/gemini_messages/client (ask)
import pkg/sunholo/gemini_messages/wire (Piece, Text)

match ask({ url: "https://generativelanguage.googleapis.com/v1beta", key: key }, { model: "gemini-3.5-flash-lite", effort: "", messages: messages, native: [], tools: [] }, hear) {
  Ok(r) => r.content,
  Err(t) => t.why
}
```

Run with `--caps Stream --stream-allow-domains generativelanguage.googleapis.com`.

## Rules

- **Tools:** answer every call in `r.calls` with a message of role `tool` and the call's id. `arguments` can be broken JSON: answer such a
  call with an error.
- **Reasoning:** after a step with calls, add `{ call: firstCall.id, items: r.native }` to `native` and send it with later requests. Google says
  reasoning must go back unchanged.
- **`v1beta` or `v1`:** tool arguments stream only at an address that ends in `/v1beta`, where Google calls it a preview, for Gemini 3 and later.
  With `/v1`, the stable one, they come whole.
- **Effort** is Gemini's thinking level: `minimal`, `low`, `medium`, `high` or `xhigh`. Not every model has all of them. `""` is the model's own.
- **Storing:** every request says `store: false`. Without it Google keeps conversations, for 55 days on the paid tier.
- **Caching** is automatic. `cached` says how much of `tokensIn` was. Only add to the end of a conversation to keep it.
- **Errors:** `ask` never tries again by itself. `Trouble.retryable` says whether waiting could help. A blocked reply is a `Trouble` too.
- **Tokens:** `tokensOut` leaves out `thinking`; both are billed as output.
- One call at a time in a process. To be able to stop a call at any moment, run it in a process of its own.
- `finish` is `stop`, `tool_calls`, or `length` when the reply was cut off. `calls` is then empty.
- Pictures in `media` are not sent.

## Google Cloud (Vertex AI)

```ailang
import pkg/sunholo/gemini_messages/vertex (open)

match open("") { Ok(server) => ask(server, request, hear), Err(why) => Err({ why: why, retryable: false }) }
```

- `open` finds the project (`GOOGLE_CLOUD_PROJECT`, or gcloud's own) and a sign-in token with `sunholo/gcp_auth`: `GOOGLE_ACCESS_TOKEN`,
  `gcloud auth application-default login`, or the Google machine it runs on. Service account key files are not read.
- Call `open` before each `ask`: a token lasts an hour.
- `GOOGLE_CLOUD_LOCATION` is `global` (the default), `us` or `eu`. Google has this API in no single region.
- It adds the effects `FS`, `Net` and `Env`. Allow the addresses in `hosts()` with `--stream-allow-domains`. On a Google machine add
  `--net-allow-http --net-allow-metadata`.
- `onVertex` and `nameOf` read a model name such as `vertex:gemini-3.5-flash-lite`.
- Tool arguments come whole, because this uses `v1`.
- Keep `native` steps from Google Cloud apart from those made with an API key. Whether one side takes reasoning signed by the other is not known.

## Not known yet

Which JSON Schema keywords in a tool's `parameters` Gemini refuses. The harness packages' own tools are fine, and so are conversations begun
with another provider, whose tool calls have no Gemini reasoning.
