# sunholo/undo

## Modules

- `sunholo/undo/store`: `begin`, `saving`, `undo`, `redo`, `depth`, `backTo`, `copyTo`, and the type `Place`. Effect: `FS`.
- `sunholo/undo/journal` (pure): `rows` and `news` put a `Report` into words. The rest is how the journal is kept.

## Use

```ailang
import pkg/sunholo/undo/journal (news, rows)
import pkg/sunholo/undo/store (begin, saving, undo)

let at = { dir: "${session}.undo", cwd: cwd, by: show(getPid()) }

begin(at, message)                                  -- for each message from the person, before the model is asked
let done = saving(at, path, \_. writeTheFile())     -- round each change; done.result is what your tool said

match undo(at) {                                    -- for /undo; redo(at) for /redo
  Ok(r) => { forEachE(println, rows(cwd, r)); tellTheModel(news(cwd, r)) },
  Err(why) => println(why)
}
```

## Rules

- **One folder for each conversation.** Give helpers the same `dir` and a `by` of their own, and don't call `begin` for them. Then what
  they changed is undone with the message they worked for.
- **Going back several messages:** note `depth(at)` with each message, and `backTo(at, thatNumber)` takes back all that came after. If
  `problem` is not empty it stopped part-way; `done` says what it did. `copyTo(at, dir)` is for a new conversation that starts from there.
  [`sunholo/sessions`](../sessions) notes the number and makes the new conversation.
- **Tell the model** with `news`, or it goes on as if its changes still stand.
- **An edit is never stopped** because a file could not be kept. `problem` then says so: show it to the person.

## What holds

- All files changed for one message go back together. Another `undo` goes one message further back.
- Nothing is lost by undoing. What is there is kept first, even if it was changed by hand since, and `redo` brings it back. If it can't be
  kept, no file is touched.
- A run that was stopped half-way through a change can be undone.
- Files come back byte for byte. One that had been removed comes back with ordinary permissions.

## Limits

- Changes made by shell commands, or by other tools you don't wrap, are not known and not undone.
- Folders that were made stay.
- The copies stay in `dir` until you delete it, and are not encrypted.
