# harness_test

`ailang test` keeps `test` blocks pure. This package runs the tests that can't be: those that write files, start programs or wait.

Each test gets a process and an empty folder of its own. Several run at once. One that crashes is reported with its error, and one that hangs is stopped after a time limit, together with everything it started.

A test takes the path of its folder, and returns `""` if all is well, or what is wrong:

```ailang
module my/tests/notes

import std/fs (readFile, writeFile)
import std/io (exit)
import pkg/sunholo/harness_test/check as Check
import pkg/sunholo/harness_test/check (all, has, same)

func keeps(dir: string) -> string ! {FS} {
  writeFile("${dir}/note", "buy tea")
  all([same("the note", readFile("${dir}/note"), "buy tea"), has(readFile("${dir}/note"), "tea")])
}

-- At most 6 at once, and 60 seconds for each.
export func main() -> () ! {IO, Env, FS, Process, Stream, Clock} = exit(Check.main([
  ("a note is kept", keeps)
], 6, 60))
```

The program starts itself again for each test, so it needs to know its own command, `CHECK_SELF`. A small script does that:

```sh
#!/bin/sh
export CHECK_SELF="$0"
exec ailang run --caps IO,FS,Env,Process,Stream,Clock --no-print --entry main notes.ail -- "$@"
```

`./notes` runs all tests, and `./notes kept` those with "kept" in their name. It prints what failed and exits with 1 if anything did.

All tests in one list must name the same effects.

`program` starts other programs with a clean environment: they get `PATH`, `HOME` and `TMPDIR`, the variables you name, and never your keys. It gives their exit code and what they printed.

`web` is a web server that the test plays while a program runs. What the server knows is an ordinary value: each request changes it, and the test gets it back at the end. Answers can be slow, come bit by bit or break off. It needs `zsh` and `sh`.

It needs macOS or Linux, for `sh`, `ps` and `mktemp`.
