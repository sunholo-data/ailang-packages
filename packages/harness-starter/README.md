# Harness starter

A small coding agent for the terminal: a loop, three tools, helpers for parts of a job, streaming
Markdown, a chat prompt and room for long conversations, in about 170 lines. It runs on Claude or OpenAI: the model's name decides which.

> [!WARNING]
> It runs the model's commands and writes files without asking first.

```sh
ailang install sunholo/harness_starter
export ANTHROPIC_API_KEY=...            # or OPENAI_API_KEY
export HARNESS_MODEL=claude-haiku-5-5   # or gpt-6-luna
harness-starter                         # chat
harness-starter "fix the failing test"  # one job
```

To make your own, copy `main.ail` and `ailang.toml`. [AGENT.md](AGENT.md) says what to change where.
