# Changelog

## 0.23.0

- It asks before a command runs, a tool of an MCP server is used, or a file outside the project changes, with [`permissions`](../permissions) 0.4.0. Helpers ask too.
- **Changed for scripts:** where nobody can answer, the answer is no. `--no-ask` runs it as before.

## 0.22.2

- With `sunholo/sessions` 0.3.0: a saved conversation says when each thing in it happened.

## 0.22.1

- Uses `sunholo/compaction` 0.2.2, `sunholo/sessions` 0.2.2 and `sunholo/model_choice` 0.3.0.
- With `terminal_ui` 0.6.0.

## 0.22.0

- `write` makes Word, PowerPoint, Excel and OpenDocument files from Markdown, and `edit` changes words in a Word file, with `documents` 0.2.0. `/undo`
  takes both back.
- With `web_pages` 0.2.1.

## 0.21.0

- `read` gives PDF, Office and e-book files as Markdown, and the text in scans and pictures, with [`documents`](../documents). PDFs need poppler, and
  pictures need uv. `HARNESS_OCR` chooses what reads pictures: `small`, `docling` or `off`.
- `write` and `edit` refuse those files, as text would spoil them.
- With `web_pages` 0.2.0.

## 0.20.3

- With `coding_tools` 0.2.1, `extensions` 0.3.0 and `skills` 0.1.1: a folder that can't be read no longer ends the harness.
- With `mcp_servers` 0.7.1.

## 0.20.2

- Uses `web_pages` 0.1.1, so it no longer needs an override for `a2ui`.

## 0.20.1

- Uses `mcp_servers` 0.7.0. Nothing changes in what the harness does.

## 0.20.0

- A card that an MCP server's tool sends (A2UI 1.0) is shown as one, and the model gets its text instead of the raw data.

## 0.19.0

- The model can look things up in AILANG's documentation, and send the AILANG team feedback if you ask it to, through AILANG's own MCP server. Nothing is
  sent there but what it looks up or you report. To turn it off, put `"ailang": { "enabled": false }` under `mcpServers` in `~/.harness/mcp.json`.

## 0.18.0

Security fix. Commands, extensions and MCP servers got every environment variable except the model and search keys. Now they get only the ones
they need to work, so keys for AWS, GitHub, a database and so on stay with the harness.

- **Breaking:** if your commands need another variable, name it: `HARNESS_KEEP="GH_TOKEN AWS_PROFILE"`. An MCP server's own variables go in the `env` of its settings.
- Helpers are the same program, so they still get everything, and hold back the same from what they run.

## 0.17.0

- Runs on Gemini too, with `sunholo/gemini_messages`: `-m flash-lite`, or any name that starts with `gemini-`.
- Gemini on Google Cloud (Vertex AI), with a Google sign-in instead of a key: `-m vertex:gemini-3.5-flash-lite`.

## 0.16.0

- `/login NAME` signs in to a remote MCP server through the browser, and `/logout NAME` forgets it.
- Breaking: `main` needs the capability `Rand`.

## 0.15.0

- Needs AILANG 1.7.0. With the new versions of the packages for OpenAI, Claude, MCP servers and helpers, which keep their state in the
  event loop. What helpers do is shown at once, and no `.harness-helpers` file is made.

## 0.14.0

- `/rewind` lists your messages, and `/rewind N` goes back to before one of them, in a new session, with the file changes made since taken
  back. With `sunholo/sessions` 0.2.0 and `sunholo/undo` 0.2.0.

## 0.13.0

- Web pages, with `sunholo/web_pages`: `web_fetch` reads one, or a PDF or Office file, as Markdown. `web_search` is there if you have a key for Ollama, Brave, Exa or Tavily;
  `WEB_SEARCH` chooses one, or `off`. Commands and MCP servers don't get to see those keys.

## 0.12.0

- MCP servers, with `sunholo/mcp_servers`: list them in `~/.harness/mcp.json`, in the format other agents use. It needs the `Net` capability now.

## 0.11.0

- A to-do list, with `sunholo/todo`: the model keeps it on longer jobs, and `/todo` shows it.
- Questions, with `sunholo/questions`: the model can ask you to choose, and you type a number or your own words. Only where you type line
  by line; a single command and helpers never stop to ask.

## 0.10.0

- Skills, with `sunholo/skills`: the model opens a `SKILL.md` when a job matches it, and `/name what to do` uses one directly. They are
  read from `~/.harness/skills`, and from `.agents/skills` and `.claude/skills` in your home folder and in the current one.

## 0.9.0

- `/undo` puts back the files changed for your last message, what helpers did included. `/redo` brings the changes back. With `sunholo/undo`.

## 0.8.1

- New tool results that are too big to fit are shortened, with `sunholo/compaction` 0.2.0. Before, a step that read many files could pass the limit.

## 0.8.0

- The model can write tools of its own and use them at once, with `sunholo/extensions`. They stay in `~/.harness/extensions`.
- Extensions can also refuse a tool call (`on_call`) or change a result (`on_result`).

## 0.7.0

- Also edits part of a file and searches, with `sunholo/coding_tools`: `edit`, `grep` and `glob` join `read`, `write` and `bash`.
- `read` gives line numbers. Long output keeps its end as well as its start.
- Commands don't see the usual variables for model keys.

## 0.6.0

- `-m haiku` picks a model by a short name, and `--models` lists them, with `sunholo/model_choice`. Without either, the first one with a key is used.
- `~/.harness/models` can hold names of your own, and a command that fetches a key.
- `--resume` goes on with the session's own model.
- `HARNESS_MODEL` still works. It must be a name on the list, or have a `-` or `:` in it.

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
