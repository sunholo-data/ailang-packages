# sunholo/gemini_agents

Run Deep Research through the Vertex AI Interactions API using Application Default Credentials. The package effect ceiling is `Net`, `FS`, `Env`, `IO`.

For an app beside this checkout’s `packages/` directory, add this dependency to `ailang.toml` and run `ailang lock`.

```toml
[dependencies]
"sunholo/gemini_agents" = { path = "../packages/gemini-agents" }
```

```ailang
import pkg/sunholo/gemini_agents/request (startBody)
import pkg/sunholo/gemini_agents/agents (deepResearch)
import std/string (contains)

test "prepare a research request locally" {
  let body = startBody("Compare tidal power sites", "study-42");
  contains(body, deepResearch()) && contains(body, "study-42")
}
```

`agents` defines supported IDs and retry rules. `request` builds URLs and bodies, while `answer` extracts reports and sources. Use `interaction` to start, poll or cancel a run. Only the smoke check needs `IO`.

See [AGENT.md](AGENT.md) for details.
