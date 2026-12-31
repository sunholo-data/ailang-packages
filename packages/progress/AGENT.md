# sunholo/progress

Pure. Keep one `Watch` for each run.

```ailang
import pkg/sunholo/progress/watch (Watch, start, step, nudge, status, told)

let w2 = step(w, [{ reads: ["a.md"], changes: [], command: "", result: text }])   -- after each step: every call in it
let say = nudge(w2, maxSteps)      -- "" while all is well
let w3 = if say == "" then w2 else told(w2)    -- and send `say` to the model
```

- **`nudge`** speaks up when, over the last 30 steps, no file was changed with your file tools and at least 60% of what the tools
  returned had been returned before (lines of 40 characters or more, at least 20,000 characters in all). At most once in 30 steps.
- **`status`** says how many steps were used, which files were changed, and which were looked at most. Send it after old results were left out.
- `reads` and `changes` are for tools that name a file. Give a shell command as `command`: files named in it count as looked at. What a
  command changes is not known, and the note says so.
- **`hint`** suggests making a tool after 8 throwaway scripts in 30 steps. Send it once, then call `hinted`.
- Send any of them as a new message at the end, so that the provider's cache stays good.

The limits come from one recorded run of 632 steps that delivered nothing, where the first nudge would have come at step 101, and 44 ordinary sessions, where none would have.
