# sunholo/coding_tools

## Modules

- `sunholo/coding_tools/calls` (pure): `schemas`, `decodeAction`, `describe`, `change`; type `Action`.
- `sunholo/coding_tools/run` (`FS`, `Process`): `run`, `command`, `modelKeys`; type `Place`.
- `sunholo/coding_tools/check`: `noCheck` (pure), `ailangCheck` (`Process`).
- `sunholo/coding_tools/text` (pure): `applyEdit`, `clip`, `numbered`, `occurrences`, `commandLimitMs`.
- `sunholo/coding_tools/lines` (pure): `edit`, `tagOf`; types `Change`, `Outcome`.

## Use

```ailang
import pkg/sunholo/coding_tools/calls (decodeAction, describe, schemas)
import pkg/sunholo/coding_tools/check (noCheck)
import pkg/sunholo/coding_tools/run (modelKeys, run)

-- schemas("text") goes to the model. Then, for a call of its:
let action = decodeAction(call.name, call.arguments)
println(describe(action))
let result = run(action, { edit: "text", seen: "", hidden: modelKeys() }, noCheck)
```

A bad call becomes `Bad(why)`, and `run` turns that into an error for the model. So handle your own tools before `decodeAction`.

## Choices

- **Editing:** give `schemas` and `Place.edit` the same value, `"text"` or `"lines"`. `"lines"` keeps what the model has read in the folder
  `seen`, which must not be shared by runs that go on at once.
- **The check:** a function from the path and the new text to what the model should be told, or `""`. For AILANG:
  `\\path text. ailangCheck("ailang", path, text)`.
- **Hidden variables:** `bash` commands don't see the ones named in `hidden`. They must be plain variable names.

## Limits

- **No permission or sandbox.** Ask the person before `run` if you want that, or run the harness somewhere safe.
- A command gets 2 minutes, or what the model asks for up to 10. The program's own `--process-timeout` must allow that.
- `grep`, `find` and `sh` must be there. If you use `--process-allowlist`, name them, and `ailang` for its check.
- `read` is for text files.
