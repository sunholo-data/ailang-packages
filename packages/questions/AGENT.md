# sunholo/questions

One pure module, `sunholo/questions/ask`.

```ailang
import pkg/sunholo/questions/ask as Ask (answer, shown, take, tool, waiting)

-- Offer Ask.tool(), but only when a person is there. When the model calls it, the answer is take(arguments).
-- After the tool calls of a step:      let qs = waiting(messages)
-- If there are any, show shown(qs), which is Markdown, and end the turn.
-- When the person sends a line:        message("user", answer(waiting(messages), line))
```

- **Offer it only when someone can answer.** In a script the run would stop at the question. Keep it from helpers too.
- **`waiting` needs the calls and their results**, and stops at the newest message with the role `user`. If your harness writes messages in the
  person's name, leave those out first (`isPerson` in `sunholo/compaction/log` tells them apart).
- **After a restart** `waiting` finds the question again, so show it when a session is resumed.
- Your harness's own commands, such as `/undo`, should be looked for before `answer`.
- The text comes from the model. Clean it before you print it to a terminal.
