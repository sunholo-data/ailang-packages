# New harness

Answer a few questions and get a coding agent of your own: one AILANG file, built from packages, that is yours to change.

```sh
ailang install sunholo/new_harness
new-harness                                              # asks
new-harness tidy --about "You tidy folders." --without web,mcp
./tidy/tidy                                              # start it
```

| Part | What it adds | Package |
|---|---|---|
| `permissions` | Asks you before a command runs or a file outside the project changes | [`permissions`](../permissions) |
| `documents` | Reads PDFs, Office files, e-books, scans and pictures of text, and makes Office files | [`documents`](../documents) |
| `web` | Reads web pages, and searches the web | [`web_pages`](../web-pages) |
| `mcp` | Tools from MCP servers | [`mcp_servers`](../mcp-servers) |
| `helpers` | Hands parts of a job to helpers | [`subagents`](../subagents) |
| `skills` | Folders with instructions for a kind of work | [`skills`](../skills) |
| `todo` | A to-do list the model keeps | [`todo`](../todo) |
| `questions` | Questions with choices for you | [`questions`](../questions) |
| `undo` | `/undo`, `/redo` and `/rewind` | [`undo`](../undo) |

Every harness has a chat, streaming Markdown, six tools for files and commands, saved sessions, room for long conversations,
tools the model writes itself, and Claude, Gemini or OpenAI. With no parts it is about 270 lines, and with all of them about 450.
What you leave out is not in the code or its dependencies, and without `web` and `mcp` it doesn't ask AILANG for `Net` either.

> [!WARNING]
> Without `permissions`, the harness runs the model's commands and writes files without asking first. With it, a command that you allow can still do whatever you can.

Those commands get none of your keys from the environment. For a harness called `tidy`, `TIDY_KEEP="GH_TOKEN"` gives them one by name.

It writes to a new folder with the harness's name, fetches the packages and checks that the result compiles.
