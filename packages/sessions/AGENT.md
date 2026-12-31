# sunholo/sessions

## Modules

- `sunholo/sessions/store`: `folder`, `create`, `createAt`, `add`, `keepStep`, `useModel`, `note`, `load`, `latest`, `turn`, `turns`, `rewind`. Effects: `FS`, and `Clock` in those that write, since every line gets a `timestamp`.
- `sunholo/sessions/file` (pure): `parse`, `header`, `line`, `modelLine`, `stepLine`, `messages`, `stepsBy`, `own`, `changesAt`,
  `turnRows`, `pickTurn`, `rewindNews`, and the types `Session`, `About`, `Kept`, `Step`, `Turn`.

## Use

```ailang
import pkg/sunholo/sessions/store (add, create, folder, latest, load)
import pkg/sunholo/compaction/log (Said, message)

let dir = folder("${home}/.my-agent/sessions", cwd)
create(dir, now(), getPid(), { model: model, effort: "", cwd: cwd }, [])    -- Ok(path)
add(path, Said(message("user", "hello")))                                  -- before you act on it

match latest(dir, cwd) { Some(path) => load(path), None => Err("nothing to resume") }
```

`load` gives a `Session`: `log` is what `sunholo/compaction` works on, and `messages(session)` is what to send the model now.

## Rules

- **Add each thing before taking the next step.** Then a stopped run loses nothing that was finished.
- **Reasoning:** after a step with tool calls, `keepStep(path, { by: "openai", step: { call: firstCall.id, items: reply.native } })`.
  `stepsBy("openai", session)` gives them back in the form `sunholo/openai_responses` and `sunholo/anthropic_messages` take. A provider
  refuses another one's steps, so `by` must differ between them.
- **Your own lines:** `note(path, key, value)`, read back with `own(key, session)`. These keys already mean something: `role`,
  `usage`, `trim`, `cut`, `model`, `native_for`, `typed`.
- **Changing model:** `useModel`. `session.about` has the last one used.
- **Going back to a message:** call `turn(path, typed, depth(at))` just before you add each message from the person, with `depth` from
  [`sunholo/undo`](../undo), or 0 without it. Then, for `/rewind N`:

  ```ailang
  let all = turns(path)                               -- Ok; show turnRows(all, 20) to choose from
  let t = pickTurn(all, n)                            -- Ok
  match changesAt(t, all) { Some(keep) => backTo(at, keep), None => ... }    -- None: not noted, so leave the files
  rewind(path, newPath, t)                            -- Ok(newPath); then add(newPath, Said(fromHarness(rewindNews(true))))
  ```

  Take the files back first, and stop if that fails. The old session is not changed: tell it with `news` from `sunholo/undo`.
- **Two runs must not add to one session at a time.** Nothing stops them, and their messages would be mixed.
- Files are not encrypted, and hold all that the model read. Don't put keys in them.
- A line that can't be read is passed over: a stopped run may leave a broken one at the end.
