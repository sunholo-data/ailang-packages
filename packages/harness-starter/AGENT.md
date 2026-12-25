# sunholo/harness_starter

A complete coding agent in one file (`sunholo/harness_starter/main`), to copy and change. It is a starting point, not a library to import.

| To change | Edit in `main.ail` |
|---|---|
| What the model may do | `tools` (what it reads) and `use` (what happens) |
| Which models it can use | `think`, and `main` for the key |
| How it behaves | the system message in `main` |
| How it looks | `show1`, `called` |
| What happens when a conversation gets long | `room` |
| Helpers for parts of a job | `help` and `rules`; take out the `task` tool in `answer` to have none. A copy with another name needs it in `HARNESS_COMMAND` |
| When it stops | `answer`, and its limit of 50 steps |

It has no saved sessions and no way to stop a reply.
[Oh My AILANG](https://github.com/sunholo-data/ohmyailang) shows one way to do each.

It runs any command the model asks for, without asking. AILANG limits its network access to `api.openai.com` and
`api.anthropic.com`, but not that of the commands it runs.

After a change, run `uvx pytest run_test.py`: it plays the model with a script, so it costs nothing.
