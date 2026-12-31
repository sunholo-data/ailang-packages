# Changelog

## 0.3.0

AG-UI 1.0. Every event this package writes was checked against the official 1.0 schema, and read by `@ag-ui/client` 1.0.9.

- New events: `RunEnded` (how a run ended, with token usage), `StepStarted`, `StepFinished`, five for reasoning, three for subagents, `StateDelta`,
  `MessagesSnapshot` and `ActivitySnapshot`.
- A run can stop to ask the person: `RunEnded(thread, run, Interrupted([...]), usage)`. The answer arrives in `resume` of the next request.
- **Breaking:** `Event` has more cases, so a `match` that lists them all needs the new ones or a `_`. A `RUN_FINISHED` with an outcome or usage decodes
  to `RunEnded`.
- **Breaking:** `RunAgentInput` has `context` and `resume`, and `AgentTool` has `parameters`.
- Fixed: an assistant message without content was refused, but clients send one back after every tool call. Reasoning and activity messages were
  refused too; now they are left out, since they are for display. In a message made of parts, the text is kept and the rest is named, as in `[image left out]`.
- Needs AILANG 1.7.0.

## 0.2.2

`input.ail` imports `isOk` from `std/result` for the contract of `decodeAll`. `decodeAll` now declares its decoder parameter as a function, `f: (Json) -> Result[b, string]`. It used to be the type variable `f`, which claimed any type at all while the body called it. Rigid signature type variables (sunholo-data/ailang#2304) reject that. The codecs are unchanged.

Earlier AILANG releases never type-checked `requires`/`ensures` clauses, so these mistakes compiled. sunholo-data/ailang#2283 type-checks them. Once it ships, every program that imports this package would fail to compile. The fix also compiles on the current release, v0.60.2.
