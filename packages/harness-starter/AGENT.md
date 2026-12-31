# sunholo/harness_starter

A complete coding agent in one file (`sunholo/harness_starter/main`), to copy and change. It is a starting point, not a library to import.

| To change | Edit in `main.ail` |
|---|---|
| What the model may do | `tools` (what it reads) and `use` (what happens). To edit by line numbers, or check each saved file, see [`coding_tools`](../coding-tools/AGENT.md) |
| Which models it can use | `models` for the short names and keys, `think` and `setup` for another provider |
| How it behaves | the system message in `main` |
| Tools the model writes itself, and hooks | `host` in `setup`: the folder `~/.harness/extensions` and which hooks run; `called` runs them. See [`extensions`](../extensions/AGENT.md) |
| How it looks | `show1`, `called` |
| What happens when a conversation gets long | `room` |
| Helpers for parts of a job | `help` and `rules`; take out the `task` tool in `answer` to have none. A copy with another name needs it in `HARNESS_COMMAND` |
| What it asks you about | `deed`: what each tool does. **Add your own tools that run commands or change files**, or they run without a question. See [`permissions`](../permissions/AGENT.md) |
| Whether it may ask you things | `begin`: `asks` is on only where you type line by line |
| Whether it reads the web | `Web.tools` in `answer`, and `Web.call` in `perform` |
| Which MCP servers it has, and signing in to them | `main`: the files given to `Mcp.read`; `/login` and `/logout` are in `talk` |
| Which skills it has | `setup`: the folders in `skills`, your own first |
| What `/undo` covers | `fileOf`: the file a call changes. Add your own tools that change files. Commands are not covered |
| Where conversations are saved | `open`: `~/.harness/sessions`. Change the folder in a copy, so the two don't mix |
| When it stops | `answer`, and its limit of 50 steps |

It saves everything a conversation holds, unencrypted. It has no way to stop a reply and keep the chat open.
[Oh My AILANG](https://github.com/sunholo-data/ohmyailang) shows one way to do that.

It asks before a command runs, but a command that was allowed can do whatever you can. AILANG limits its network access to `api.openai.com`,
`api.anthropic.com` and `generativelanguage.googleapis.com`, but not that of the commands it runs.

After a change here, run `harness-tests/run harness-starter` in this repository: a script plays the model, so it costs nothing.
To test a harness of your own like that, see `sunholo/scripted_model`.
