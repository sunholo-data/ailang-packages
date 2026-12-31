# sunholo/cron

Find scheduled times from five-field cron expressions in UTC or an IANA time zone. The calculations require no effects and leave job execution to your application.

```sh
ailang install sunholo/cron@latest
```

Save this as `example_test.ail` in your package and run `ailang test example_test.ail`.

```ailang
module local/example/example_test

import std/result (Ok, Err)
import std/option (Some)
import pkg/sunholo/cron/cron (parse, nextRunMs)

test "find the first quarter hour strictly after the Unix epoch" {
  match parse("*/15 * * * *") {
    Ok(schedule) => nextRunMs(schedule, 0) == Some(900000),
    Err(_) => false
  }
}
```

The `cron` module checks UTC timestamps with `matchesMs` and lists upcoming runs with `nextNRunsMs`. For local schedules use `zone` and its `nextRunInZone` or `prevRunInZone`. Timestamps are Unix milliseconds throughout.

See [AGENT.md](AGENT.md) for the full API.
