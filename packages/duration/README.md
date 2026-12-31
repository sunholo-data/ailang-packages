# sunholo/duration

Calculate and format signed durations with millisecond precision. No clock or other effects are required.

```sh
ailang install sunholo/duration@latest
```

Save this as `example_test.ail` in your package and run `ailang test example_test.ail`.

```ailang
module local/example/example_test

import pkg/sunholo/duration/duration (fromMs, toHms)

test "format elapsed time including milliseconds" {
  toHms(fromMs(90250)) == "00:01:30.250"
}
```

The `duration` module provides `parseHms`, `parseIso8601`, `add`, `sub`, and `toHuman`. ISO durations can include minutes (`PT1M`). Calendar months and years have no fixed length and are rejected.

See [AGENT.md](AGENT.md) for the full API.
