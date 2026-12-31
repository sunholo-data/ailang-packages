# sunholo/agui

Pure AG-UI protocol codecs for AILANG: typed events, JSON/SSE encoding, strict
decoding and sequential run validation. Zero effects — runnable anywhere.

## Install

```sh
ailang install sunholo/agui@0.3.0
```

```ailang
import pkg/sunholo/agui/events (RunStarted, TextContent, encodeEvent, decodeEvent, validateRun)
```

## Effects

None. Every module is pure; no capabilities required. (The package ceiling
declares `IO` solely for the offline `_smoke.ail` boot gate.)

## Quickstart

```ailang
module myapp/agentui

import pkg/sunholo/agui/events (RunStarted, TextStart, TextContent, TextEnd,
  RunFinished, validateRun, jsonLines, sseFrame)
import std/io (println)
import std/result (isOk)

export func main() -> () ! {IO} {
  let run = [RunStarted("t1", "r1"), TextStart("m1"), TextContent("m1", "hello"),
    TextEnd("m1"), RunFinished("t1", "r1")];
  println("legal run: ${show(isOk(validateRun(run)))}");
  println(jsonLines(run));
  -- one SSE frame per event: "data: {json}\n\n"
  println(sseFrame(TextContent("m1", "hi")))
}
```

## Request side

`sunholo/agui/input` decodes what a client sends to start a run:
`decodeRunAgentInput(raw) -> Result[RunAgentInput, string]` — required
`threadId`/`runId`, strict role discrimination (user, assistant, system,
developer, tool; tool messages must carry `toolCallId`), tool names required,
`state`/`forwardedProps` defaulted to empty objects. Malformed JSON and unknown
roles are errors; empty message/tool lists are valid. Reasoning and activity messages are left out.

## Asking the person

End the run with `RunEnded(threadId, runId, Interrupted([i]), [])`, where `i.reason` is `"input_required"`, `"confirmation"` or
`"tool_call"`. The client's next request has the answer in `resume`: `{ interruptId, cancelled, payload }`.

Round-trip: `decodeEvent(encodeEvent(e))` reconstructs every supported event;
unsupported or malformed upstream events decode to `Err` — nothing is silently
coerced into a supported type.

## The Event type

`RunStarted(threadId, runId)`, `RunFinished(threadId, runId)`, `RunError(message)`,
`TextStart(messageId)`, `TextContent(messageId, delta)`, `TextEnd(messageId)`,
`ToolStart(toolCallId, toolName)`, `ToolArgs(toolCallId, delta)`,
`ToolEnd(toolCallId)`, `ToolResult(messageId, toolCallId, content)`,
`StateSnapshot(Json)`, `Custom(name, Json)`,
`RunEnded(threadId, runId, outcome, usage)`, where `outcome` is `Success`, `Interrupted([Interrupt])` or `Cancelled`,
`StepStarted(name)`, `StepFinished(name)`, `ReasoningStart(messageId)`, `ReasoningTextStart(messageId)`,
`ReasoningContent(messageId, delta)`, `ReasoningTextEnd(messageId)`, `ReasoningEnd(messageId)`,
`SubagentStarted(id, name)`, `SubagentFinished(id)`, `SubagentError(id, message)`, `StateDelta(patch)`,
`MessagesSnapshot(messages)`, `ActivitySnapshot(messageId, activityType, content)`.

`eventName` returns the canonical AG-UI discriminator string per variant
("RUN_STARTED", "TEXT_MESSAGE_CONTENT", …); `eventJson`/`decodeEvent` share that
single mapping.

## Sequential run profile

`validateRun` enforces a deliberately narrower profile than AG-UI itself:

- the run starts with `RunStarted` and ends with exactly one terminal event
  (`RunFinished` matching the run identity, or `RunError`);
- one active text stream and one active tool at a time;
- `ToolEnd` closes argument streaming, NOT tool execution;
- tool arguments must be complete JSON before `ToolEnd`, and a `ToolResult`
  requires completed arguments;
- `StateSnapshot`/`Custom` may appear anywhere inside the run.

The decoder accepts only this subset (assistant role for text). Optional
metadata/extensions are not retained by the typed representation — do not use it
as a lossless proxy for arbitrary upstream events. `jsonLines` and `sseFrame` are
serializers, not a live HTTP server.

For A2UI fixed layouts, put `a2ui_operations` in a tool result JSON object per
upstream AG-UI's A2UI middleware; consumers register a compatible catalog.
`ailang-demos/discord` demonstrates real draft creation and deterministic replay.

## Validation

- `ailang test --package .` and `ailang pkg quality --strict .`
- Every kind of event was checked against the official [AG-UI 1.0 schema](https://docs.ag-ui.com/spec/1.0/schema.json).
- `@ag-ui/client` 1.0.9 ran the coding agent [Oh My AILANG](https://github.com/sunholo-data/ohmyailang) through this package, with tool calls and a question.
