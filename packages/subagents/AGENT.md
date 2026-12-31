# sunholo/subagents

Gives a harness helpers: the model calls one tool, several agents work at once, and only their answers come back.

## Modules

- `sunholo/subagents/task` (pure): `tool(rules)`, `parse(arguments, rules)`, `brief(task)`, `report(outcomes)`, and the types
  `Task`, `Rules`, `Outcome`.
- `sunholo/subagents/pool`: `runAll(jobs, atOnce, heard)` and the types `Job`, `Ended`. Effects: `Process`, `Stream`, and those
  of `heard`.

## Use

```ailang
import pkg/sunholo/subagents/pool (runAll)
import pkg/sunholo/worker_rpc/env (baseAnd)
import pkg/sunholo/subagents/task (Rules, brief, parse, report, tool)

pure func rules() -> Rules = { most: 4, models: [] }

-- Offer tool(rules()) to the model. When it calls `task`:
match parse(call.arguments, rules()) {
  Err(e) => "error: ${e}",
  Ok(ts) => {
    let done = runAll(map(\t. { name: t.name, command: "my-agent", arguments: [brief(t)], env: baseAnd(["OPENAI_API_KEY"]) }, ts), 4, \name line. println("${name}: ${line}"))
    report(map(\e. { name: e.name, failed: e.code != 0, answer: join("\n", e.lines) }, done))
  }
}
```

Run with `--caps IO,FS,Process,Stream`. If your program calls no model itself, add `--stream-allow-domains none.invalid`.

## Rules

- **Don't offer `task` to helpers**, or they can start helpers of their own, and the cost multiplies.
- **Name what each helper writes**, such as its session file, before you start them. Helpers that start together and name
  files by the clock pick the same name.
- **`env`** is what a helper gets of the environment: the base variables and the ones you name. A helper that is your own program may need
  `InheritAll`, everything; then it should hold back your keys from what it runs. With `--process-allowlist`, name `sh`.
- **Files:** helpers share the folder. The tool tells the model never to give two of them the same file; nothing enforces it.
- **Models:** the model may only pick a name in `rules.models`. With none, the tool doesn't offer the choice.
- `runAll` returns when all have ended, in the order given. A helper that fails doesn't stop the others. It has no time limit:
  give your helpers one.
- Stopping your program stops its helpers too.
