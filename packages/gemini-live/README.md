# sunholo/gemini_live

Build Gemini Live messages and parse responses in pure AILANG. The package effect ceiling is `IO`.

For an app beside this checkout’s `packages/` directory, add this dependency to `ailang.toml` and run `ailang lock`.

```toml
[dependencies]
"sunholo/gemini_live" = { path = "../packages/gemini-live" }
```

```ailang
import pkg/sunholo/gemini_live/messages (buildRealtimeText)
import std/string (contains)

test "prepare a realtime text frame" {
  let frame = buildRealtimeText("Hello");
  contains(frame, "realtimeInput") && contains(frame, "Hello")
}
```

`endpoints`, `config` and `voices` help configure sessions. Send frames from `messages` over your own WebSocket and read replies with `parsers`. Use `tts` for batch speech synthesis. Only the smoke check needs `IO`.

See [AGENT.md](AGENT.md) for details.
