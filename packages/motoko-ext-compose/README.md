# sunholo/motoko_ext_compose

Let Motoko draft, check and run AILANG snippets for a task. The package effect
ceiling is `IO`, `AI`, `Net`, `Stream`, `Process`, `FS`, `Env`, `Clock`,
`SharedMem`.

With `ailang-packages` checked out beside your project, add these dependencies
to your `ailang.toml`.

```toml
[dependencies]
"sunholo/motoko_ext_abi" = { path = "../ailang-packages/packages/motoko-ext-abi" }
"sunholo/motoko_ext_compose" = { path = "../ailang-packages/packages/motoko-ext-compose" }
```

Save this as `example_test.ail`, replacing `demo/app` with your package name.
Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import pkg/sunholo/motoko_ext_compose/guard (parse_declared_effects)

test "inspect the effects before running a snippet" {
  let code = "func report() -> () ! {FS, IO} { () }";
  match parse_declared_effects(code) {
    ["FS", "IO"] => true,
    _ => false
  }
}
```

`register.register_with_config` loads the profile settings for `compose`. Use
`guard` for snippet checks, `validator` for validation and `retry` for retry
decisions. The example scans a declaration as text. It cannot verify the effects
used by the body.
