# Changelog

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- No behaviour change.

## 0.1.0

- Initial Layer 3/4 release (`[effects] max = ["Process", "Stream"]`, zero external package dependencies).
- `sunholo/worker_rpc/protocol`: 100% pure JSON-RPC 2.0 / NDJSON framing (`RpcError`, `RpcRequest`, `RpcResponse`, `FrameError`, `makeRequest`, `makeNotification`, `makeSuccess`, `makeErrorResponse`, `encodeRequest`, `encodeResponse`, `encodeBatch`, `decodeRequest`, `decodeResponse`, `decodeLines`, `frameError`, `formatFrameError`, `extractResult`, `matchResponseId`).
- `sunholo/worker_rpc/session`: thin `std/process` + `std/stream` adapters (`ManagedWorker`, `startWorker`, `sendRequest`, `sendBatch`, `writeFrame`, `finishInput`, `stopWorker`, `streamResponses`).
- Pure offline unit tests covering round-trips, batch NDJSON encoding, error frames, envelope validation, and ID matching.
