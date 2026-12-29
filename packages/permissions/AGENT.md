# sunholo/permissions

Before each tool call, work out the deed and ask if there is a question:

```ailang
import pkg/sunholo/permissions/rule (question, refusal, answer, Free, Changes, Runs, Uses, Once, Always, No)
import pkg/sunholo/permissions/place (real)
import pkg/sunholo/permissions/relay (wait, reply)

let rules = { inside: real("/", cwd), guarded: [real("/", harnessHome), real(cwd, ".git")], granted: granted }
match question(rules, Changes(real(cwd, path))) {
  None => run(),
  Some(q) => match ask(q) { Once => run(), Always => { remember(q.grant); run() }, No(why) => refusal(why) }
}
```

- **Name every deed.** `Runs(command)` for anything that reaches a shell, background jobs too. `Changes(real(cwd, path))` for writes and edits.
  `Uses(name, input)` for tools you didn't write, such as an MCP server's. `Free` only for what you hold to limits yourself.
- **Always pass the path through `real`.** It follows links and `..`. It gives "" when it can't tell, and that is asked about.
- **Guard the harness's own folder and `.git`.** Extensions, settings and hooks in there run as code later.
- **Show `q.what` whole**, cleaned for the terminal. It holds the model's text, so a cut-off command could hide its end.
- `granted` is yours to keep, for one session at most, in a guarded folder.

`relay` is for a harness whose run is another process than the one the person talks to. The run prints its question as an event and calls
`wait(dir, id, ms)`; the other calls `reply(dir, id, answer)`. No answer is a no. Make `dir` with mode 700, and stop the run to withdraw the question.

This is no sandbox. An allowed command can do anything, also change what this package reads. To confine an agent, run it in one.
