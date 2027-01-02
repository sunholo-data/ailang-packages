# sunholo/motoko_ext_a2a

Delegate Motoko tasks to remote Agent2Agent (A2A) agents, with one tool per
configured agent. The package effect ceiling is `Net`, `FS`, `Env`, `Rand`, `IO`.

With `ailang-packages` checked out beside your project, add these dependencies
to your `ailang.toml`.

```toml
[dependencies]
"sunholo/motoko_ext_abi" = { path = "../ailang-packages/packages/motoko-ext-abi" }
"sunholo/motoko_ext_a2a" = { path = "../ailang-packages/packages/motoko-ext-a2a" }
```

Save this as `example_test.ail`, replacing `demo/app` with your package name.
Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import pkg/sunholo/motoko_ext_a2a/types (A2AAgent, A2AConfig)

test "a reviewer has a remote skill address" {
  let reviewer: A2AAgent = {
    name: "review", url: "http://localhost:8080",
    description: "Review a patch", skill_id: "main.review"
  };
  let cfg: A2AConfig = { agents: [reviewer] };
  match cfg.agents {
    [agent] => agent.skill_id == "main.review",
    _ => false
  }
}
```

`register.register_with_config` reads `a2a.json` from `MOTOKO_PROFILE_DIR`
(default `.`) through `config.read_a2a_config`. The file has the same `agents`
structure as the example. `a2a.make_hooks` names the tool `delegate_to_review` and
sends the skill ID with the task.
