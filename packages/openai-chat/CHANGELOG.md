# Changelog

## 0.1.0

First release (`M-AI-PACKAGE-BACKED-PROVIDERS` M3).

- `wire`: pure Chat Completions codec supporting `OpenAI`, `OpenRouter` (`provider` routing + `reasoning`),
  `DeepSeek` (`reasoning_content` carry-over), and `OllamaV1` (`reasoning` + Hermes `<tool_call>` recovery).
- `client.ask`: streaming client over `std/ai/transport` (`! {AI}`) with zero `Env`, `Stream`, or `SharedMem`
  capabilities and normalized `reportUsage` OTLP reporting.
