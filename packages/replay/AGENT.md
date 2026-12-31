# sunholo/replay

Pure, except for what your own method does.

```ailang
import pkg/sunholo/compaction/room (builtInPick, builtInSummary)
import pkg/sunholo/replay/run (Recorded, Limit, replay, steps)
import pkg/sunholo/replay/table (table)

let was = replay(log, Recorded, builtInPick, builtInSummary)
let big = replay(log, Limit(400000), builtInPick, builtInSummary)
join("\n", table([(Recorded, was), (Limit(400000), big)]))
```

- **To try a method of your own**, pass it instead of `builtInPick` and `builtInSummary`.
- **To try another package** on each step, such as `sunholo/progress`: `steps(log)` gives the calls of each step with their results.
- **`forgotten`** is the part of the tools' text that the model had been given before and no longer saw. **`inView`** it had been given before
  and still saw. Only lines of 40 characters or more count. A high `forgotten` means that the limit cost it something.
- **`events`** says at which step room was made, and how.

How it stays close to the real thing:

- Tokens are worked out from the provider's own counts in the log.
- Where the rules ask for notes or a summary that was never written, a stand-in of the length usual for this model takes its place. If it mostly
  wrote no notes, there are none here either.
- Its replies stay as they were, so this shows what the rules do and not what the model would have done.
