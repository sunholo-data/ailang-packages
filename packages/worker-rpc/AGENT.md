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
import pkg/sunholo/worker_rpc/env (
  WorkerEnv, KeepOnly, InheritAll, baseNames, baseAnd, Command, cleanCommand, problem
)
import pkg/sunholo/worker_rpc/session (
  ManagedWorker, startWorker, startWorkerWith, writeFrame, sendRequest, sendBatch,
  finishInput, stopWorker, streamResponses, streamResponsesWith, foldResponses
)
```

## What a worker can see

`startWorker` and `streamResponses` give the child only `baseNames()`: `PATH`, `HOME`, `USER`, `LOGNAME`, `SHELL`, `TERM`,
`TMPDIR`, `LANG`, `LC_ALL`, `LC_CTYPE` and `TZ`. A key it needs has to be named:

```ailang
startWorkerWith(baseAnd(["OPENAI_API_KEY"]), "node", ["worker.js"])   -- the base and one key
startWorkerWith(KeepOnly(["PATH"]), "node", ["worker.js"])            -- exactly this
startWorkerWith(InheritAll, "node", ["worker.js"])                    -- everything, as before 0.2.0
```

You give names, never values: arguments can be seen by every user of the machine. For `std/process` or `std/stream` calls of
your own, `cleanCommand(env, cmd, args)` gives the command that starts a program this way.

**This is not a sandbox.** A child runs as the same user. It can read that user's files, and on most systems the environment
of the program that started it (`/proc/<pid>/environ` on Linux, `ps` on macOS). Run code you don't trust as another user or in a container.

**It costs a detour.** `std/process` and `std/stream` can't yet set the environment of a program they start in the
background, so it is started through `sh`, `awk` and `env`:

- `--process-allowlist` has to allow `sh`, and then no longer limits which worker is started. With `InheritAll` the command itself is checked.
- It needs a POSIX system. On Windows use `InheritAll`.
- A command with `=` in its name or `-` in front is refused, unless with `InheritAll`.
- A program that isn't there gives `startWorker` an `Err`, and `onResponse` a `WorkerExited(127, _)`.

## Architecture & Current Stdlib Surface

- `protocol.ail` is **100% pure (`! {}`)** and offline-testable. Every encoded frame is single-line JSON terminated by `\n`.
- `session.ail` exposes two thin adapters matching AILANG's current `std/process` and `std/stream` primitives:
  - **Writable stdin worker** (`std/process.spawnProcessResult` + `writeProcessStdin` + `closeProcessStdin` + `cancelProcess`): `startWorker`, `startWorkerWith`, `sendRequest`, `sendBatch`, `finishInput`, `stopWorker`.
  - **Streaming NDJSON stdout reader** (`std/stream.asyncExecProcessLines` + `selectEventsWith`): `streamResponses`, delivering decoded `Result[RpcResponse, FrameError]` per line. `foldResponses` collects them into a value instead.
- Note: AILANG's current `std/process` does not yet provide a combined bidirectional `readProcessStdout` handle alongside `writeProcessStdin`, so `session.ail` keeps the stdin-writer and stdout-stream halves explicit rather than simulating full-duplex I/O.

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode env.ail protocol.ail session.ail
ailang test --package .
ailang run --entry main _smoke.ail
WORKER_RPC_PROBE=secret ailang run --caps Process,Stream --entry main live_check.ail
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
