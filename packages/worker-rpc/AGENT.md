# sunholo/worker_rpc — Agent Guide

D5 pure-AILANG persistent worker JSON-RPC 2.0 NDJSON framing protocol with thin `std/process` + `std/stream` adapters (`[effects] max = ["Process", "Stream"]`, zero external package dependencies).

## Import Paths

```ailang
import pkg/sunholo/worker_rpc/protocol (
  RpcError, RpcRequest, RpcResponse, FrameError,
  makeRequest, makeNotification, makeSuccess, makeErrorResponse,
  encodeRequest, encodeResponse, encodeBatch,
  decodeRequest, decodeResponse, decodeLines,
  frameError, formatFrameError, extractResult, matchResponseId,
  isNotification, isErrorResponse
)
import pkg/sunholo/worker_rpc/session (
  ManagedWorker, startWorker, writeFrame, sendRequest, sendBatch,
  finishInput, stopWorker, streamResponses
)
```

## Architecture & Current Stdlib Surface

- `protocol.ail` is **100% pure (`! {}`)** and offline-testable. Every encoded frame is single-line JSON terminated by `\n`.
- `session.ail` exposes two thin adapters matching AILANG's current `std/process` and `std/stream` primitives:
  - **Writable stdin worker** (`std/process.spawnProcessResult` + `writeProcessStdin` + `closeProcessStdin` + `cancelProcess`): `startWorker`, `sendRequest`, `sendBatch`, `finishInput`, `stopWorker`.
  - **Streaming NDJSON stdout reader** (`std/stream.asyncExecProcessLines` + `selectEventsWith`): `streamResponses`, delivering decoded `Result[RpcResponse, FrameError]` per line.
- Note: AILANG's current `std/process` does not yet provide a combined bidirectional `readProcessStdout` handle alongside `writeProcessStdin`, so `session.ail` keeps the stdin-writer and stdout-stream halves explicit rather than simulating full-duplex I/O.

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode protocol.ail session.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --strict .
```

## Credits & Inspiration

Framing ergonomics inspired by Python `jsonrpcclient`, implementing the JSON-RPC 2.0 specification over newline-delimited JSON (NDJSON) streams.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
