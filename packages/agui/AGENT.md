# sunholo/agui

Pure AG-UI codecs for AILANG. Import `pkg/sunholo/agui/events`. The package ceiling
declares IO solely for the offline `_smoke.ail` boot gate (`ailang run -caps IO
--entry main _smoke.ail`); every library module is pure (zero effects) — consumer
programs need no capabilities beyond their own effects.

Install: `ailang install sunholo/agui@0.3.0`. Full quickstart, the sequential
run profile and the round-trip guarantee: package README.md and
`ailang pkg-docs sunholo/agui` (this file).

Second module `sunholo/agui/input` decodes the request side: `decodeRunAgentInput`
parses the RunAgentInput payload a client sends to start a run — required
`threadId`/`runId`, strict role discrimination (user, assistant, system,
developer, tool; tool messages must carry toolCallId), tool names required,
`state`/`forwardedProps` defaulted to empty objects, and `context` and `resume` (answers to interrupts). Malformed JSON and unknown
roles are errors; reasoning and activity messages are left out.

`Event` constructors: RunStarted(threadId, runId), RunFinished(threadId, runId),
RunError(message), TextStart(messageId), TextContent(messageId, delta),
TextEnd(messageId), ToolStart(toolCallId, toolName), ToolArgs(toolCallId, delta),
ToolEnd(toolCallId), ToolResult(messageId, toolCallId, content), StateSnapshot(Json),
Custom(name, Json),
RunEnded(threadId, runId, outcome, usage), where outcome is Success, Interrupted([Interrupt]) or Cancelled,
StepStarted(name), StepFinished(name), ReasoningStart(messageId), ReasoningTextStart(messageId),
ReasoningContent(messageId, delta), ReasoningTextEnd(messageId), ReasoningEnd(messageId),
SubagentStarted(id, name), SubagentFinished(id), SubagentError(id, message), StateDelta(patch),
MessagesSnapshot(messages), ActivitySnapshot(messageId, activityType, content).

Functions: eventName(Event), eventJson(Event), encodeEvent(Event), decodeEvent(string),
jsonLines([Event]), sseFrame(Event), validateRun([Event]). `eventName` returns the
canonical AG-UI type discriminator per variant ("RUN_STARTED", "TEXT_MESSAGE_CONTENT",
…) and is the single source of the type mapping shared by `eventJson` and `decodeEvent`.

`validateRun` implements a sequential profile: one active text stream and one
active tool at a time; a matching terminal run event; complete JSON arguments before
ToolEnd; a ToolResult before successful completion. ToolEnd closes argument
streaming, NOT execution. Errors may terminate an interrupted stream.

The decoder accepts only the documented subset (assistant text role). Unsupported
variants are errors. Optional metadata/extensions are not retained by the typed
representation: do not use it as a lossless proxy for arbitrary upstream events.
`jsonLines` and `sseFrame` are serializers, not a live HTTP server.

For A2UI fixed layouts, put `a2ui_operations` in a tool result JSON object as described
by upstream AG-UI's A2UI middleware; consumers register a compatible catalog.
`ailang-demos/discord` demonstrates real draft creation and deterministic replay.

Specification: https://docs.ag-ui.com/spec/1.0 and its schema.json.
