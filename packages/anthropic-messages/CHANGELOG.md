# Changelog

## 0.3.0

- Added `sunholo/anthropic_messages/transport` (`ask(route, request, hear) -> Result[Finished, Trouble] ! {AI, e}`)
  over `std/ai/transport` — sends only protocol headers (`anthropic-version`, `anthropic-beta`), leaves auth
  to the host, requires zero `Env`, `Stream`, or `SharedMem` capabilities, and reports normalized usage via
  `reportUsage`. Existing `client.ask` is unchanged.

## 0.2.0

Needs AILANG 1.7.0, for its event loop that carries state.

- It keeps its state in the event loop now, not in shared memory, so it no longer needs the `SharedMem` capability, and several calls
  can run in one process.

## 0.1.0

First release.

- `client.ask`: one streaming call with tools; pieces as they arrive, then the whole reply with token counts.
- `wire`: builds the request and reads the reply. Pure.
