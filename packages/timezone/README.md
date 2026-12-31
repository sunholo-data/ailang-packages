# sunholo/timezone

Convert Unix timestamps in milliseconds to local times in IANA zones. Supply the timestamp yourself so no clock or other effects are needed.

```sh
ailang install sunholo/timezone@latest
```

Save this as `example_test.ail` in your package and run `ailang test example_test.ail`.

```ailang
module local/example/example_test

import std/result (Ok)
import pkg/sunholo/timezone/tz (formatInTz)

test "show the Unix epoch in Tokyo" {
  formatInTz(0, "Asia/Tokyo", "%Y-%m-%d %H:%M") == Ok("1970-01-01 09:00")
}
```

The `tz` module also parses local times with `parseInTz` and finds day boundaries with `startOfDayInTz` and `endOfDayInTz`. Business day calculations count Monday through Friday, including holidays.

See [AGENT.md](AGENT.md) for the full API.
