# sunholo/todo

One pure module, `sunholo/todo/list`.

```ailang
import pkg/sunholo/todo/list as Todo (current, progress, rows, take, tool)

-- Offer Todo.tool(). When the model calls it, the answer is take(arguments).
-- To show it at any time: rows(current(messages))
```

- **The model sends the whole list each time.** There are no item numbers or edits to get wrong. A call with a mistake in it changes nothing.
- **Give `current` the whole conversation.** After compaction the list may no longer be in what the model is sent, but it is still in the log.
- `few(items, most)` cuts a list for a small space; finished items go first. `unfinished` says if anything is left.
- The text comes from the model. Clean it before you print it to a terminal.
- Keep it from helpers: the list belongs to the main conversation.
