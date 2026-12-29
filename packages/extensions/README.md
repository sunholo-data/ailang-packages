# Extensions for AILANG agents

Lets the model write a tool while it works, and use it in its next step. An extension is one AILANG file:

```ailang
module count

import std/fs (readFile)
import std/list (length)
import std/string (split)

-- Count the lines in a file.
export func count_lines(a: { path: string }) -> string ! {FS} = show(length(split(readFile(a.path), "\n")))
```

Its type is the tool's schema, the comment is its description, and its effects are all it may use. There is nothing to register.
Some names are hooks: `on_call` can refuse a tool call, `on_result` can change a result.

> [!WARNING]
> An extension with the `Process` effect can do anything you can. Load them only from a folder of the person's own.

[AGENT.md](AGENT.md) has the interface. [`harness_starter`](../harness-starter) is a small complete example.

```sh
ailang install sunholo/extensions
```

`harness-tests/run extensions` in the repository tests it with real extension files.
