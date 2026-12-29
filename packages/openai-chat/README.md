# OpenAI Chat Completions for AILANG

Pure wire codec and host-keyed `! {AI}` transport client for OpenAI-compatible
`/chat/completions` endpoints: **OpenAI** (legacy `gpt-4*`), **OpenRouter**,
**DeepSeek**, and **Ollama `/v1`**.

Uses `std/ai/transport` — **zero `Env`, `Stream`, or `SharedMem` capabilities required**.
See [AGENT.md](AGENT.md) for the interface and dialect rules.

```sh
ailang install sunholo/openai_chat
```

For OpenAI frontier/reasoning models (`gpt-5*`, `gpt-6*`, `o1*`, `o3*`, `codex`),
use [`sunholo/openai_responses`](../openai-responses) instead.
