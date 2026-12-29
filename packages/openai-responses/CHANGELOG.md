# Changelog

## 0.3.0

- Added `sunholo/openai_responses/transport` (`ask(route, request, hear) -> Result[Finished, Trouble] ! {AI, e}`)
  over `std/ai/transport` — requires zero `Env`, `Stream`, or `SharedMem` capabilities in confined episodes
  and reports normalized usage via `reportUsage`. Existing `client.ask` is unchanged.

## 0.2.0

Needs AILANG 1.7.0, for its event loop that carries state.

- It keeps its state in the event loop now, not in shared memory, so it no longer needs the `SharedMem` capability, and several calls
  can run in one process.

## 0.1.0

First release, taken from the coding agent Oh My AILANG.

- `client.ask`: one streaming call with tools; pieces as they arrive, then the whole reply with token counts.
- `wire`: builds the request and reads the reply. Pure.
