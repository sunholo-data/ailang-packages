# sunholo/motoko_ext_omnigraph

Give Motoko tools for reading, changing and branching an Omnigraph workspace.
The effect ceiling is `Process, FS, Env, SharedMem, IO`.

The registry copy of `sunholo/motoko_ext_abi@2.2.0` was withdrawn. For local use,
set its entry under `[dependencies]` in `packages/motoko-ext-omnigraph/ailang.toml`
in a development copy of this repository.

```toml
"sunholo/motoko_ext_abi" = { path = "../motoko-ext-abi" }
```

Run these commands from a project next to the `ailang-packages` checkout.

```bash
ailang add --path ../ailang-packages/packages/motoko-ext-omnigraph
ailang lock
```

```ailang
import std/json (jo, kv, js)
import pkg/sunholo/motoko_ext_omnigraph/args (arg_string)

export pure func main() -> string {
  let args = jo([kv("branch", js("review"))]);
  arg_string(args, "branch", "main")
}
```

This returns `"review"`. If the key is missing or its value is not a string,
`arg_string` returns the fallback `"main"`.

`register_with_config` in `register` looks for `omnigraph/omnigraph.yaml`
under `MOTOKO_WORKDIR` (default `.`). Without that file the extension
advertises no tools.

`omnigraph` also handles tool calls and policy decisions. `args`, `types`,
`normalize` and `guardrail` support argument handling and mutation checks.
`prompts` loads agent instructions and `exec` runs the CLI.

On AILANG 1.10.0 the example works, but the full package check fails
because `exec.ail` matches the older single-field `Timeout` constructor.
