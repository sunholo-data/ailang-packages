# Changelog

## 0.5.0

- Breaking only in that the program now also needs the `Clock` effect.
- Conversations are saved as they happen, with `sunholo/sessions`. `--resume` goes on with the last one in the folder, also after a run that was stopped.

## 0.4.0

- The model can hand parts of a job to helpers that work at once, with `sunholo/subagents`. Each is another run of this
  program: `HARNESS_COMMAND` says how to start it, `harness-starter` if left out.

## 0.3.0

- Runs on Claude too, with `sunholo/anthropic_messages`, when `HARNESS_MODEL` starts with `claude-`.
- A tool call whose arguments are not valid JSON gets an error; it used to run with empty arguments.

## 0.2.0

- Long conversations stay inside the limit, with `sunholo/compaction`. `HARNESS_CONTEXT` sets the limit in tokens, 200,000 if left out.
- Fixed: a tool result of more than about 10,000 characters stopped the program.

## 0.1.0

First release: a coding agent in one file, built on `openai_responses` and `terminal_ui`.
