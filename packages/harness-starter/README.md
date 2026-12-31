# Harness starter

A small coding agent for the terminal: a loop, six tools, helpers for parts of a job, streaming
Markdown, a chat prompt, saved sessions, permissions, undo, going back to an earlier message, skills, a to-do list, questions, MCP servers, web pages and room for long conversations, in about 450 lines. It runs on Claude, Gemini or OpenAI: the model's name decides which.
Your own names for models, and commands that fetch keys, go in `~/.harness/models`: see [`model_choice`](../model-choice).
Ask it for a tool of your own, and it writes one in `~/.harness/extensions` and uses it at once: see [`extensions`](../extensions).

It asks you before a command runs, a tool of an MCP server is used, or a file outside the project changes. You can allow a thing once, or for the session, the project or
everywhere; that is kept in `~/.harness/allowed`. Your rules for Claude Code and Codex count too. Where nobody can answer, such as in a script, the answer is no:
use `--no-ask` there if you accept what the model may do. See [`permissions`](../permissions).

Those commands get `PATH`, `HOME` and what compilers need of your environment, but none of your keys. To give them more, name it:
`HARNESS_KEEP="GH_TOKEN AWS_PROFILE"`. This is no sandbox: they can still read your files.

```sh
ailang install sunholo/harness_starter
export ANTHROPIC_API_KEY=...            # or OPENAI_API_KEY or GEMINI_API_KEY
harness-starter                         # chat, with the first model that has a key
harness-starter -m luna                 # choose one; --models lists them
harness-starter "fix the failing test"  # one job
harness-starter --no-ask "tidy up"      # without questions
harness-starter --resume                # go on with the last one in this folder
```

To make your own, let [`new_harness`](../new-harness) make a copy with the parts you want, or copy `main.ail` and `ailang.toml`. [AGENT.md](AGENT.md) says what to change where.
