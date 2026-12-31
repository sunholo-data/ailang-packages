# sunholo/compaction

Pure: it works on a list and does no input or output. It suits any provider, and any way of keeping the conversation.

## How it makes room

1. **Notes.** When the conversation goes over the limit, the model is asked to write down what it still needs.
   If it writes next to nothing, it is asked once more, for notes only, and after that for a summary (3).
2. **Leaving out.** After that reply, old tool results are replaced by a one-line note, down to half the limit.
   The `recall` tool brings one back.
3. **Handoff.** If that would not be enough, the model is asked for a summary instead. The summary then stands in for its
   older replies and calls.

If the results of the last step take it more than a quarter over the limit, they are shortened first: the model gets the start and end of each, and `recall` with
`from` returns the rest. They get the room that is left, and at least a quarter of the limit. So set the limit to at most three quarters of what the model takes.

Otherwise it does nothing when it would save less than a tenth of the limit, because each change makes the provider read everything
afresh.

## Use

Keep a `[Entry]`, oldest first, and only add to it:

```ailang
import pkg/sunholo/compaction/log (Said, Counted, message, sent, leftOut)
import pkg/sunholo/compaction/room (Full, makeRoom, builtInPick, builtInSummary)

let made = makeRoom(log, 200000, Full, builtInPick, builtInSummary)
let log2 = log ++ made.add                  -- made.say is for the person
-- send sent(log2) to the model, with recallTool() among the tools if leftOut(log2)
let log3 = log2 ++ [Counted(tokensInAndOut), Said(reply)]
```

- **Before each request:** `makeRoom` with `Full`.
- **After each reply:** add `Counted` with the provider's token count, then `Said` with the reply. Add `Counted(0)` if there is no count; then sizes are guessed.
- **When a request fails and `tooLong(why)` is true:** `makeRoom` with `Refused`, and send again if `saved > 0`.
- **When a reply has no tool calls and `onlyNotes(log)` is true:** the job may not be done. Add `goOn()` and ask again.
- **When the model calls `recall`:** answer with `recall(log, arguments)`.
- **To save it:** `encode` gives one line of JSON for each entry, and `decode` reads it back. Lines of your own in the same file give `None`.

## Your own method

Pass functions in place of the built-in ones. They may have effects, such as asking a cheaper model.

- `Choice -> Option[Result[[int], string]]` picks results to leave out, by their `n`.
- `Older -> Option[Result[Answer, string]]` gives `Summary(text)`, or `Ask(request)` for the model to answer.

`None` means the built-in way. `Err(why)` is told to the person, and then the built-in way is used.

## What always holds, whatever the method

- Every message from the person stays, and so does the system prompt.
- A call is never sent without its result, or a result without its call.
- A result the model has not seen yet is never left out. If it doesn't fit, its start and end are sent.

`ailang verify` proves the rules that decide what may go (`rules`). The rest is tested, partly by playing an agent for
hundreds of steps.

## Limits

- The person's own messages are never shortened. If they alone are too long, `makeRoom` can't help.
- A message from the person that starts with `<harness>` counts as the harness's own. Use `fromHarness` for those you add.
- Message media is not saved by `encode`.
