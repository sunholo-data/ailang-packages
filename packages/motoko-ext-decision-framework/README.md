# sunholo/motoko_ext_decision_framework

Add guidance to Motoko’s system prompt when a task mentions extension development,
self-modification or publishing. The package is pure (`[effects] max = []`).

With `ailang-packages` checked out beside your project, add these dependencies
to your `ailang.toml`.

```toml
[dependencies]
"sunholo/motoko_ext_abi" = { path = "../ailang-packages/packages/motoko-ext-abi" }
"sunholo/motoko_ext_decision_framework" = { path = "../ailang-packages/packages/motoko-ext-decision-framework" }
```

Save this as `example_test.ail`, replacing `demo/app` with your package name.
Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import pkg/sunholo/motoko_ext_decision_framework/register (register_with_config)

test "register prompt guidance without adding tools" {
  let hooks = register_with_config(0);
  match hooks.provided_tools {
    [] => hooks.id == "decision_framework",
    _ => false
  }
}
```

The only exported module, `register`, returns hooks from `register_with_config`.
The argument is ignored. The prompt hook checks task keywords on each step. Enable
it by including `decision_framework` in the profile’s `extensions.order` list.
