# Changelog

## 0.2.0

- **Security:** a worker got every environment variable of the program that started it, API keys and passwords included. `startWorker` and `streamResponses` now pass on only `env.baseNames()`: `PATH`, `HOME`, `USER`, `LOGNAME`, `SHELL`, `TERM`, `TMPDIR`, `LANG`, `LC_ALL`, `LC_CTYPE` and `TZ`.
- **Breaking:** a worker that needs another variable must have it named: `startWorkerWith(baseAnd(["MY_KEY"]), cmd, args)`. `InheritAll` gives the old behaviour.
- **Breaking:** without `InheritAll`, workers are started through `sh`, so a `--process-allowlist` has to allow `sh`, and Windows needs `InheritAll`. `AGENT.md` says what this protects and what it does not.
- Needs AILANG 1.7.0.
- New module `env` (`WorkerEnv`, `baseNames`, `baseAnd`, `cleanCommand`, `problem`), and `startWorkerWith`, `streamResponsesWith` and `foldResponses` in `session`.
- `maxLineBytes` of `streamResponses` was passed on as a priority and limited nothing. A longer line now gives `TransportError`.
- The licence text and the list of sources (`[attribution]`) are in the package.
- `live_check.ail` checks with real programs what a child receives.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- No behaviour change.

## 0.1.0

- Initial Layer 3/4 release (`[effects] max = ["Process", "Stream"]`, zero external package dependencies).
- `sunholo/worker_rpc/protocol`: 100% pure JSON-RPC 2.0 / NDJSON framing (`RpcError`, `RpcRequest`, `RpcResponse`, `FrameError`, `makeRequest`, `makeNotification`, `makeSuccess`, `makeErrorResponse`, `encodeRequest`, `encodeResponse`, `encodeBatch`, `decodeRequest`, `decodeResponse`, `decodeLines`, `frameError`, `formatFrameError`, `extractResult`, `matchResponseId`).
- `sunholo/worker_rpc/session`: thin `std/process` + `std/stream` adapters (`ManagedWorker`, `startWorker`, `sendRequest`, `sendBatch`, `writeFrame`, `finishInput`, `stopWorker`, `streamResponses`).
- Pure offline unit tests covering round-trips, batch NDJSON encoding, error frames, envelope validation, and ID matching.
