# Changelog

## 0.2.0

- Added `sunholo/ollama_stream/transport` (`streamChat(route, model, userMessage, handler) -> Result[unit, AIError] ! {AI, e}`)
  over `std/ai/transport` — handles NDJSON `/api/chat` streaming without requiring `Stream` or `SharedMem`.
- Fixed non-exhaustive `StreamEvent` match in `client.ail` by handling `ProcessExited(_, _)`.

## 0.1.0

Initial release: streaming NDJSON `/api/chat` client over `std/stream`.
