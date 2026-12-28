# sunholo/cron

## When to use this package
Pure 5-field cron expression parser, matcher, and next-run UTC scheduler built over `std/datetime` (`[effects] max = []`, 0 external dependencies).

## Quick start
```ailang
import pkg/sunholo/cron/cron (parse, matchesMs, nextRunMs, nextNRunsMs)

let expr = parse("*/15 9-17 * * MON-FRI");
```

## Exported types & functions (`sunholo/cron/cron`)
- Type: `CronExpr` (`{ minutes, hours, doms, months, dows, domWildcard, dowWildcard, source }`).
- `parse(expr: string) -> Result[CronExpr, string]`
- `matchesMs(expr: CronExpr, utcMs: int) -> bool`
- `nextRunMs(expr: CronExpr, afterUtcMs: int) -> Option[int]`
- `nextNRunsMs(expr: CronExpr, afterUtcMs: int, n: int) -> [int]`

## Semantics
- Fields: `minute (0-59) hour (0-23) dom (1-31) month (1-12) dow (0-6, 7=Sunday)`.
- Macros: `@yearly`/`@annually`, `@monthly`, `@weekly`, `@daily`/`@midnight`, `@hourly`.
- Vixie cron DOM/DOW rule: if both `dom` and `dow` are restricted (neither raw field is `*`), a date matches when **either** `dom` OR `dow` matches; otherwise both must match.
- `nextRunMs` returns the earliest minute boundary (`:00.000Z`) strictly after `afterUtcMs` within a 100-year search horizon (handles leap years and century boundaries), or `None` for impossible schedules such as `0 0 30 2 *`.

## Validation
```bash
ailang check --package .
ailang check --strict-bytecode cron.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits & Inspiration

Scheduling API inspired by Python `croniter` and R `cronR`, following 5-field POSIX / Paul Vixie cron expression syntax and standard macros.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
