# sunholo/motoko_ext_fmt

This Motoko extension previews formatting after `WriteFile` saves an `.ail` file.
It reports differences in the tool result and leaves the saved text as written.
The effect ceiling is `IO, Process, FS, AI, Env, Net, SharedMem, Clock, Stream`.

The registry copy of `sunholo/motoko_ext_abi@2.2.0` was withdrawn. For local use,
set its entry under `[dependencies]` in `packages/motoko-ext-fmt/ailang.toml`
in a development copy of this repository.

```toml
"sunholo/motoko_ext_abi" = { path = "../motoko-ext-abi" }
```

Run these commands from a project next to the `ailang-packages` checkout.

```bash
ailang add --path ../ailang-packages/packages/motoko-ext-fmt
ailang lock
```

```ailang
import pkg/sunholo/motoko_ext_fmt/register (register_with_config)

export func main() -> [string] {
  let hooks = register_with_config(0);
  hooks.provided_tools
}
```

The sole export, `register_with_config`, ignores its argument and returns
hooks advertising `["WriteFile"]`. Registration itself writes nothing.
The handler runs `ailang fmt` and, unless the formatter reports a parse
error (exit 3), `ailang check`. Other file types go to Motoko's default handler.
