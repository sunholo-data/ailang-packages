# sunholo/ollama_stream

Stream chat replies from Ollama and read each newline-delimited JSON chunk as it arrives. The package effect ceiling is `Stream`, `AI`, `IO`.

For an app beside this checkout’s `packages/` directory, add this dependency to `ailang.toml` and run `ailang lock`.

```toml
[dependencies]
"sunholo/ollama_stream" = { path = "../packages/ollama-stream" }
```

```ailang
import pkg/sunholo/ollama_stream/client (parseChatChunk)
import std/option (Some, None)

test "read the first token of a reply" {
  match parseChatChunk("{\"message\":{\"content\":\"Hi\"},\"done\":false}") {
    Some(chunk) => chunk.text == "Hi" && not chunk.done,
    None => false
  }
}
```

`client` builds chat requests and separates response text, thinking and completion status. Use `transport.streamChat` for an effectful chunk handler.

See [AGENT.md](AGENT.md) for details.
