# sunholo/extensions

## Modules

- `sunholo/extensions/load` (`FS`, `Process`): `reload`; type `Host`.
- `sunholo/extensions/run` (`FS`, `Process`): `call`, `refusal`, `rewrite`, `objection`, `watches`, `choose`, `summarise`.
- `sunholo/extensions/file` (pure): `changes`, `findTool`, `withBuiltIns`, `hooked`, `commandOf`, `findCommand`, `commandList`; types `Extension`, `Tool`.
- `sunholo/extensions/hook` (pure): `onCall`, `onResult`, `onStream`, `onCompact`, `onHandoff`, `command`, `all`; type `Hook`.
- `sunholo/extensions/guide` (pure): `guide`.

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
