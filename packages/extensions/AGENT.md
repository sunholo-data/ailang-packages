# sunholo/extensions

## Modules

- `sunholo/extensions/load` (`FS`, `Process`): `reload`; type `Host`.
- `sunholo/extensions/run` (`FS`, `Process`): `call`, `refusal`, `rewrite`, `objection`, `watches`, `choose`, `summarise`.
- `sunholo/extensions/file` (pure): `changes`, `findTool`, `withBuiltIns`, `hooked`, `commandOf`, `findCommand`, `commandList`; types `Extension`, `Tool`.
- `sunholo/extensions/hook` (pure): `onCall`, `onResult`, `onStream`, `onCompact`, `onHandoff`, `command`, `all`; type `Hook`.
- `sunholo/extensions/guide` (pure): `guide`.
- `sunholo/extensions/own` (`FS`, `Process`): `reload`, `call`, `isOwn`, `guide`, `onlyFiles`; type `Own`.

## Use

```ailang
let host = { ailang: "ailang", files: [], dir: "${home}/.my-agent/extensions", scratch: "${home}/.my-agent/run-${show(getPid())}", keep: buildNames(), hooks: [onCall(), onResult()] }

-- At the start: exts = reload(host, []), and add guide(host.dir, host.hooks) to the system prompt.
-- Offer the model withBuiltIns(yourTools, exts).
-- For each call of its:
let no = refusal(host, exts, c.name, c.arguments)
let out = if no != "" then "error: ${no}" else rewrite(host, exts, c.name, c.arguments, match findTool(exts, c.name) {
  Some(t) => match call(host, t, c.arguments, 120000) { Ok(s) => s, Err(e) => "error: ${e}" },
  None => yourOwn(c)
})
let exts2 = reload(host, exts)              -- so that a tool just written is there for the next step
let news = changes(exts, exts2)             -- tell the person, and add it to the result for the model
```

## Tools the model writes without asking

```ailang
import pkg/sunholo/extensions/own as Own (Own, onlyFiles)

let own = { ailang: "ailang", root: cwd, dir: "${cwd}/.my-agent/${session}", scratch: "${home}/.my-agent/run-${show(getPid())}", keep: buildNames(), policy: onlyFiles(), taken: [] }

-- At the start: add Own.guide(own) to the system prompt.
-- Wherever you reload: one list, the person's extensions first.
let theirs = reload(host, exts)
let exts2 = theirs ++ Own.reload({ own | taken: namesOfAllOtherTools }, exts)
-- For each call that findTool(exts, c.name) finds:
if Own.isOwn(own, t) then Own.call(own, t, c.arguments, 120000) else call(host, t, c.arguments, 120000)
```

- `policy` is what the person agreed to: an AILANG policy file without `entry`, `fs_sandbox` and `security_mode`, which are set for each
  run. Naming one of them again is an error, so a policy can't loosen them. `onlyFiles()` allows `FS` in `root`, `Clock` and `Rand`.
- `dir` must be inside `root`, because AILANG runs nothing from outside it. It gets a `.gitignore`. `scratch` must be outside `root`.
- A tool that needs more is not loaded, and `changes` says what is missing.
- `security_mode` is always `restricted`, which leaves out `Env`, `Secret` and nearly all commands.
- Own tools are no way around a limit, and no limit for the rest: what your other tools may do is up to you.

## Hooks

Pass the ones you run as `hooks`, and call them at the right moment. A file that exports another one is not loaded, and `changes` says why.

| Hook | You call | If it crashes |
|---|---|---|
| `on_call` | `refusal`, before each tool call | The call is refused |
| `on_result` | `rewrite`, after it | The result stays, with a note |
| `on_stream` | `objection`, at each new line of a reply, if `watches` | The reply goes on; `failed` says which |
| `on_compact`, `on_handoff` | `choose`, `summarise`, with the JSON their description names | You get `Err`: use your own way |
| `cmd_NAME` | `commandOf`, `findCommand` and `call`, when the person types `/NAME` | You get `Err` |

## Rules

- **Load only from the person's own folder.** A project's folder would run a stranger's code as soon as it was opened.
- **`keep`** names the environment variables extensions get besides the base ones (`PATH`, `HOME`, the language and so on: `baseNames()` in
  `sunholo/worker_rpc/env`). They get no others. `buildNames()` is in `sunholo/coding_tools/run`.
- **Not a sandbox.** The compiler holds an extension to its effects, and refuses `AI` and `Secret`. With `Process` it can do anything.
- `scratch` must differ between runs that go on at once.
- With `--process-allowlist`, name `sh` and `ailang`. What an extension starts is not limited by it.
- If the check after a save also runs on extension files, leave them out there: `reload` checks them.
