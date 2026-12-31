# sunholo/background_jobs

Lets an agent run commands and helpers while it goes on, and tells it when they end.

## Modules

- `sunholo/background_jobs/job` (pure): `tool(helpers)`, `parse(arguments, helpers)`, `row(job, now)`, `news(ended)`, `end(text, most)`,
  `fits(name)`, and the types `Job` and `Request`.
- `sunholo/background_jobs/run`: `call(place, helper, arguments)` answers the tool. `ended(dir, most)`, `jobs(dir)`, `wait(dir, ms)`,
  `start`, `stop`, `output`, `clear(dir)`, and the type `Place`. Effects: `FS`, `Process`, `Clock`.

## Use

```ailang
import std/env (getPid)
import std/option (None)
import pkg/sunholo/background_jobs/job (news, tool)
import pkg/sunholo/background_jobs/run (Place, call, clear, ended)

let place = { dir: "${session}.jobs", owner: getPid(), keep: [] }

-- Offer tool(false) to the model. When it calls `background`:
call(place, None, arguments)

-- Before each step, and while you wait for the person:
match news(ended(place.dir, 8000)) { "" => (), text => tellTheModel(text) }

-- When the person leaves:
clear(place.dir)
```

Run with `--caps FS,Process,Clock,Env`; `sh` is the only program it starts itself.

## Rules

- **`owner`** is the process id of the program the person sees, not of a process that ends with each message. When it is gone, the
  jobs stop within about a second. With 0 nobody is watched and jobs run until they end.
- **`ended` gives each job once.** Put what it returns into the conversation, or it is lost to the model.
- **Helpers:** pass `Some(\name task. [program, argument, ...])` in place of `None`, and `tool(true)`. The command's output is the helper's
  answer. Don't offer the tool to helpers.
- **`keep`** names the environment variables a command gets besides the base ones (`PATH`, `HOME`, the language and so on: `baseNames()` in
  `sunholo/worker_rpc/env`). It gets no others. A helper started through `call` gets everything, since it needs a model.
- **A job can do whatever a shell command can.** It has no time limit.
- `clear` stops all jobs and removes the folder. If your program was killed, call it before the first job of the next run too.
- A job that starts a process group of its own (a daemon) gets away from `stop`.
