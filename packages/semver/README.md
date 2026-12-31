# sunholo/semver

Parse semantic versions, compare releases, and check dependency ranges. The package is pure and requires no effects.

```sh
ailang install sunholo/semver@latest
```

Save this as `example_test.ail` in your package and run `ailang test example_test.ail`.

```ailang
module local/example/example_test

import std/result (Ok, Err)
import pkg/sunholo/semver/semver (parse, satisfies)

test "check a release against a dependency range" {
  match parse("1.5.0") {
    Ok(v) => satisfies(v, "^1.2.0") && not satisfies(v, "~1.2.0"),
    Err(_) => false
  }
}
```

In `semver`, `compare` ignores build metadata and `maxSatisfying` finds the highest matching version. Pass bare versions such as `1.5.0` to `parse` without a leading `v`.

See [AGENT.md](AGENT.md) for the full API.
