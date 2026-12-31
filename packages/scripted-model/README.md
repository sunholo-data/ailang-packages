# scripted_model

Try a harness without a model. You write what the model says and which tools it calls; this package puts it on the wire the way OpenAI, Claude, Gemini or Gemini on Google Cloud does, and reads back what your harness sent. It costs nothing and gives the same answer every time.

It is pure. [`harness_test`](../harness-test) serves it to your harness:

```ailang
module my/tests/harness

import std/io (exit)
import std/json (js)
import std/string (join)
import pkg/sunholo/harness_test/check as Check
import pkg/sunholo/harness_test/check (all, has)
import pkg/sunholo/harness_test/web (during, open)
import pkg/sunholo/scripted_model/play (env, held, inTurn, next)
import pkg/sunholo/scripted_model/wire (Claude, call, say, use)

func readsAFile(dir: string) -> string ! {Clock, Env, FS, Process, Stream} {
  let w = open(dir)
  let script = inTurn([use([call("read", [("path", js("note"))])]), say("It says: buy tea.")])
  let (ended, seen) = during(w, [], \before request. next(Claude, script, before, request),
    { cwd: dir, env: env(Claude, w.url), cmd: "my-harness", args: ["what is in note?"], ms: 30000 })
  match seen {
    [_, second] => all([has(join("\n", held(second, "result")), "buy tea"), has(ended.out, "buy tea")]),
    _ => "it should have asked twice"
  }
}

export func main() -> () ! {IO, Env, FS, Process, Stream, Clock} = exit(Check.main([("it reads a file", readsAFile)], 4, 60))
```

- A `Reply` is made with `say`, `use` or `refuse`. Change its fields for one that is slow (`delay`, `pace`), breaks off (`cut`), keeps the connection open (`hold`) or counts tokens (`tokensIn`, `cached`, `tokensOut`).
- In place of `inTurn`, pass a function that looks at the request, for example when helpers ask at the same time.
- `env` gives the address and a key that is none. The addresses of all providers are in it, so a harness that picks the wrong one doesn't reach the real one.
- Each reply has reasoning in it, `r1`, `r2` and so on. A harness should send it back, and `held(request, "reasoning")` shows whether it does.
- A request with a wrong path or key, or in a form Gemini would turn down, gets an error and is not counted. That check is far from complete: only the real service can say if it accepts a request.
