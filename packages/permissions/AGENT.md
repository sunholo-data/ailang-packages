# sunholo/permissions

Before each tool call, work out the deed and ask if there is a question:

```ailang
import pkg/sunholo/permissions/rule (question, refusal, answer, Free, Changes, Runs, Uses, Go, Refuse, Put, Once, Always, No, Project, Session)
import pkg/sunholo/permissions/allowed (read, written)
import pkg/sunholo/permissions/others (others)
import pkg/sunholo/permissions/place (real)
import pkg/sunholo/permissions/relay (wait, reply)

let rules = { inside: real("/", cwd), guarded: [real("/", harnessHome), real(cwd, ".git")], known: read(sessionFile, root, "this session") ++ read(lastingFile, root, "always") ++ others(home, root, true).rules }
match question(rules, Changes(real(cwd, path))) {
  Go => run(),
  Refuse(why) => "error: ${why}",
  Put(q) => match ask(q) { Once => run(), Always(ns, span) => { keep(q.offers, ns, span); run() }, No(why) => refusal(why) }
}
```

- **Name every deed.** `Runs(command)` for anything that reaches a shell, background jobs too. `Changes(real(cwd, path))` for writes and edits.
  `Uses(name, input)` for tools you didn't write, such as an MCP server's. `Free` only for what you hold to limits yourself.
- **Always pass the path through `real`.** It follows links and `..`. It gives "" when it can't tell, and that is asked about.
- **Guard the harness's own folder and `.git`.** Extensions, settings and hooks in there run as code later.
- **Show `q.what` whole**, cleaned for the terminal. It holds the model's text, so a cut-off command could hide its end.
- **Show the offer that is chosen.** `q.offers` go from exactly this to a word less each time; `shown` is for the person. For a chain, the first is
  the whole of it, and then come those of each program, by `group`; let the person pick one of each, or none. `Always` has the numbers of all that were picked. There are none where a rule
  says to ask each time. Keep each of its `patterns` as a line, `written(folder, pattern)`, with the project's folder or "" for everywhere.
- **Keep those files outside the project**, and guard them and `.claude`, `.codex`, `~/.claude`, `~/.claude.json` and `~/.codex`. Otherwise the model could allow itself things.
- `others(home, root, own)` returns `unread` too: tell the person, since what such a file forbids is missed. Pass false for `own` if the model can change
  files in the project without a question.
- A rule that forbids is matched against anything in the command that looks like a program. It can be fooled: `eval`, a script, or a program by its full path.

`relay` is for a harness whose run is another process than the one the person talks to. The run prints its question as an event and calls
`wait(dir, id, ms)`; the other calls `reply(dir, id, answer)`. No answer is a no. Make `dir` with mode 700, and stop the run to withdraw the question.

This is no sandbox. An allowed command can do anything, also change what this package reads. To confine an agent, run it in one.
