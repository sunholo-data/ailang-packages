# sunholo/testing_utils

Compare values, check numeric tolerances and test rendered text against
golden fixtures with failure messages that identify the mismatch.
The package is pure (`[effects] max = []`).

Run these commands from a project next to the `ailang-packages` checkout.

```bash
ailang add --path ../ailang-packages/packages/testing-utils
ailang lock
```

```ailang
import pkg/sunholo/testing_utils/assertions (assertGolden, passed)

export pure func main() -> bool {
  passed(assertGolden("ready\r\n", "ready", "status line"))
}
```

The `assertions` module returns a `Result` from each assertion. Wrap it in
`passed` inside a `test` block to get a boolean and preserve the failure
message. Here `assertGolden` normalizes line endings and ignores one final
newline. Use `assertGoldenExact` when that newline matters.

See [AGENT.md](AGENT.md) for list comparisons, line diffs and float tolerances.
