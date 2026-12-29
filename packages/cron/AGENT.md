# sunholo/cron

## When to use this package
Pure 5-field cron expression parser, matcher, and scheduler (next and previous run, in UTC or in a time zone) built over `std/datetime` (`[effects] max = []`, 0 external dependencies).

## Quick start
```ailang
import pkg/sunholo/cron/cron (parse, matchesMs, nextRunMs, nextNRunsMs, prevRunMs)
import pkg/sunholo/cron/zone (nextRunInZone, nextNRunsInZone, prevRunInZone)

let expr = parse("*/15 9-17 * * MON-FRI");
```

## Exported types & functions (`sunholo/cron/cron`)
- Type: `CronExpr` (`{ minutes, hours, doms, months, dows, domWildcard, dowWildcard, source }`).
- `parse(expr: string) -> Result[CronExpr, string]`
- `matchesMs(expr: CronExpr, utcMs: int) -> bool`
- `nextRunMs(expr: CronExpr, afterUtcMs: int) -> Option[int]`
- `nextNRunsMs(expr: CronExpr, afterUtcMs: int, n: int) -> [int]`
- `prevRunMs(expr: CronExpr, beforeUtcMs: int) -> Option[int]`

## Time zones (`sunholo/cron/zone`)
The functions above read the fields as UTC. These read them as the clock on the wall in an IANA zone. They return `Err` for an unknown zone; moments are still UTC milliseconds.
- `nextRunInZone(expr: CronExpr, zone: string, afterUtcMs: int) -> Result[Option[int], string]`
- `nextNRunsInZone(expr: CronExpr, zone: string, afterUtcMs: int, n: int) -> Result[[int], string]`
- `prevRunInZone(expr: CronExpr, zone: string, beforeUtcMs: int) -> Result[Option[int], string]`

When the clocks change:
- A time that is skipped runs once, at the moment the clocks jump: `30 2 * * *` in Copenhagen runs at 03:00 on 29 March 2026.
- A time that comes twice runs the first time only.
- A schedule that names every hour, such as `0 * * * *`, runs whenever the clock matches, so it keeps its rhythm through both.
- Two changes within 48 hours are not supported.

**What is due now?** `prevRunInZone(expr, zone, now + 1)` is the newest run that should have happened. Run it if it is later than the last run you recorded; several missed runs then give one.

## Semantics
- Fields: `minute (0-59) hour (0-23) dom (1-31) month (1-12) dow (0-6, 7=Sunday)`.
- Macros: `@yearly`/`@annually`, `@monthly`, `@weekly`, `@daily`/`@midnight`, `@hourly`.
- Vixie cron DOM/DOW rule: if both `dom` and `dow` are restricted (neither raw field is exactly `*`; Vixie cron also treats `*/n` as unrestricted), a date matches when **either** `dom` OR `dow` matches; otherwise both must match.
- `nextRunMs` returns the earliest minute boundary (`:00.000Z`) strictly after `afterUtcMs` within a 100-year search horizon; `prevRunMs` the latest one strictly before `beforeUtcMs` (both handle leap years and century boundaries), or `None` for impossible schedules such as `0 0 30 2 *`.

## Validation
```bash
ailang check --package .
ailang check --strict-bytecode cron.ail
ailang check --strict-bytecode zone.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [POSIX.1 (The Open Group Base Specifications)](https://pubs.opengroup.org/onlinepubs/9699919799/) | specification | The five fields | IEEE and The Open Group | [see document](https://pubs.opengroup.org/onlinepubs/9699919799/) |
| [Vixie cron](https://github.com/vixie/cron) | method from | The day-of-month/day-of-week OR rule, names, steps, 7 as Sunday and @macros | Paul Vixie; Internet Systems Consortium, Inc. | [ISC](https://github.com/vixie/cron/blob/master/LICENSE) |
| [croniter](https://github.com/pallets-eco/croniter) 8.0.1 | general inspiration | Next run after a time, and the next n runs | Matsumoto Taichi, kiorky and contributors | [MIT](https://github.com/pallets-eco/croniter/blob/8.0.1/LICENSE) |
| [page_watcher (ailang-demos)](https://github.com/sunholo-data/ailang-demos) c198ebf | code from | The rules for clock changes and the search for the moment of a wall time in `zone.ail` | Sunholo | [Apache-2.0](https://github.com/sunholo-data/ailang-packages/blob/main/LICENSE) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | answers checked against | Schedule times, through a search written with datetime | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Expected values in the tests: a minute-by-minute search the writing agent wrote with Python's `datetime`; croniter was not run. For time zones, a second such search with `zoneinfo`: 2,758 cases in 19 zones around clock changes, 74,087 runs, forwards and backwards.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/cron) holds the same list for programs.
