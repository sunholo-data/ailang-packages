# sunholo/motoko_ext_microrag

This Motoko extension adds AILANG hints to the result of `WriteFile` for
`.ail` files so the model sees them on its next turn.
The effect ceiling is `IO, Process, FS, AI, Env, Net, SharedMem, Clock, Stream`.

The registry copy of `sunholo/motoko_ext_abi@2.2.0` was withdrawn. For local use,
set its entry under `[dependencies]` in `packages/motoko-ext-microrag/ailang.toml`
in a development copy of this repository.

```toml
"sunholo/motoko_ext_abi" = { path = "../motoko-ext-abi" }
```

Run these commands from a project next to the `ailang-packages` checkout.

```bash
ailang add --path ../ailang-packages/packages/motoko-ext-microrag
ailang lock
```

```ailang
import pkg/sunholo/motoko_ext_microrag/register (register_with_config)

export func main() -> [string] {
  let hooks = register_with_config(0);
  hooks.provided_tools
}
```

The only export, `register_with_config`, ignores its argument and returns
hooks advertising `["WriteFile"]`. After saving the file, the handler runs
`ailang micro-rag lint-builtin` on its contents. If the command fails or
returns no hints, the result contains just the write confirmation.
