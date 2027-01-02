# sunholo/motoko_ext_mcp

Connect Motoko to Model Context Protocol servers through the bundled Node.js bridge.
The effect ceiling is `Process, FS, Env, IO`.

The registry copy of `sunholo/motoko_ext_abi@2.2.0` was withdrawn. For local use,
set its entry under `[dependencies]` in `packages/motoko-ext-mcp/ailang.toml`
in a development copy of this repository.

```toml
"sunholo/motoko_ext_abi" = { path = "../motoko-ext-abi" }
```

Run these commands from a project next to the `ailang-packages` checkout.

```bash
ailang add --path ../ailang-packages/packages/motoko-ext-mcp
ailang lock
```

```ailang
import pkg/sunholo/motoko_ext_mcp/register (register_with_config)

export func main() -> [string] ! {Env, FS} {
  let hooks = register_with_config(0);
  hooks.provided_tools
}
```

`register_with_config` reads `mcp.json` in `MOTOKO_PROFILE_DIR` (default
`.`). A missing file gives an empty tool list. Listing configured names
this way requires no server connection.

Use `mcp` to parse configuration and build hooks, `types` for server and
tool records, and `resolve` to match tool names. `assets` locates the bridge,
`exec` runs it with Node.js, and `compress` limits output length.

On AILANG 1.10.0 the example works, but the full package check fails
because `exec.ail` matches the older single-field `Timeout` constructor.
