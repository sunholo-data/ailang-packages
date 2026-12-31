# sunholo/coding_tools

## Modules

- `sunholo/coding_tools/calls` (pure): `schemas`, `decodeAction`, `describe`, `change`; type `Action`.
- `sunholo/coding_tools/run` (`FS`, `Process`): `run`, `command`, `buildNames`; type `Place`.
- `sunholo/coding_tools/check`: `noCheck` (pure), `ailangCheck` (`Process`).
- `sunholo/coding_tools/text` (pure): `applyEdit`, `clip`, `numbered`, `occurrences`, `commandLimitMs`.
- `sunholo/coding_tools/lines` (pure): `edit`, `tagOf`; types `Change`, `Outcome`.

## Use

```ailang
import pkg/sunholo/coding_tools/calls (decodeAction, describe, schemas)
import pkg/sunholo/coding_tools/check (noCheck)
import pkg/sunholo/coding_tools/run (buildNames, run)

-- schemas("text") goes to the model. Then, for a call of its:
let action = decodeAction(call.name, call.arguments)
println(describe(action))
let result = run(action, { edit: "text", seen: "", keep: buildNames() }, noCheck)
```

A bad call becomes `Bad(why)`, and `run` turns that into an error for the model. So handle your own tools before `decodeAction`.

## Choices

- **Editing:** give `schemas` and `Place.edit` the same value, `"text"` or `"lines"`. `"lines"` keeps what the model has read in the folder
  `seen`, which must not be shared by runs that go on at once.
- **The check:** a function from the path and the new text to what the model should be told, or `""`. For AILANG:
  `\\path text. ailangCheck("ailang", path, text)`.
- **Environment:** `bash` commands get the base variables (`PATH`, `HOME`, the language and so on: `baseNames()` in `sunholo/worker_rpc/env`) and the ones named in
  `keep`, and no others. `buildNames()` are those of compilers and package managers. Let the person add more, such as `GH_TOKEN`.

## Limits

- **`keep` is no sandbox.** It keeps keys out of what a command is handed, but a program run by the same user can still read your files, and on many systems the environment of your other processes.
- **No permission or sandbox.** Ask the person before `run` if you want that, or run the harness somewhere safe.
- A command gets 2 minutes, or what the model asks for up to 10. The program's own `--process-timeout` must allow that.
- `grep`, `find` and `sh` must be there. If you use `--process-allowlist`, name them, and `ailang` for its check.
- `read` is for text files.
