# sunholo/worker_rpc

Exchange JSON-RPC 2.0 messages with a persistent worker using one JSON value per line. The package effect ceiling is `Process`, `Stream`.

For an app beside this checkout’s `packages/` directory, add this dependency to `ailang.toml` and run `ailang lock`.

```toml
[dependencies]
"sunholo/worker_rpc" = { path = "../packages/worker-rpc" }
```

```ailang
import pkg/sunholo/worker_rpc/protocol (makeRequest, makeNotification, isNotification)
import std/json (jo, kv, js)

test "only requests expect replies" {
  let params = jo([kv("state", js("ready"))]);
  isNotification(makeNotification("status", params)) &&
    not isNotification(makeRequest(1, "status", params))
}
```

`protocol` encodes and decodes frames. Use `env` to select the environment inherited by the worker and `session` to manage the process and streams.

See [AGENT.md](AGENT.md) for details.
