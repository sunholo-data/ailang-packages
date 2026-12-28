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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [NDJSON specification](https://github.com/ndjson/ndjson-spec) | specification | one JSON value per line | Thorsten Hoeger, Chris Dew, Finn Pauls and Jim Wilson | [see repository](https://github.com/ndjson/ndjson-spec) |
| [jsonrpcclient](https://github.com/explodinglabs/jsonrpcclient) 4.2.1 | interface modelled on | Idea of separate request builders and response parsing | Beau Barker | [MIT](https://github.com/explodinglabs/jsonrpcclient/blob/v4.2.1/LICENSE) |

Publications and standards:

- JSON-RPC Working Group (2010, updated 2013). JSON-RPC 2.0 Specification. <https://www.jsonrpc.org/specification> — Message format.

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/worker-rpc) holds the same list for programs.
