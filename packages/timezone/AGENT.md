# sunholo/timezone — Agent Guide

Layer 1 pure IANA timezone and calendar utilities (`[effects] max = []`, zero external package dependencies).

Requires AILANG >= 1.8.0 (Core-5 `std/datetime.{formatWith,parseFormat,formatInTimezone,tzOffsetMs,tzAbbrev,localComponentsInTz,parseInTimezone}`). Local development keeps `ailang = ">=1.6.4"` in `ailang.toml`.

## Import Paths

```ailang
import pkg/sunholo/timezone/tz (
  LocalComponents, ZonedDateTime, IsoWeek,
  convertTz, formatInTz, parseInTz, formatUtc, parseUtc,
  offsetMsAt, abbrevAt, isDst, startOfDayInTz, endOfDayInTz,
  isoWeek, quarter, isWeekend, businessDaysBetween, addBusinessDays
)
```

## Notes

- All functions are **100% pure (`! {}`)** with explicit `tsMs` (Unix epoch ms) and IANA `tzName`.
- `isDst` compares `tzOffsetMs(tsMs, tzName)` against `min(Jan 1, Jul 1)` offset in the same year, handling Northern Hemisphere, Southern Hemisphere (`Australia/Sydney`), and fixed-offset zones (`Asia/Tokyo`, `Asia/Kolkata`, `UTC`).
- `isoWeek` follows ISO 8601 (`weekday`: `1=Monday..7=Sunday`, week 1 contains Jan 4 / first Thursday).
- `businessDaysBetween` and `addBusinessDays` use Monday–Friday (no holiday calendars).

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode tz.ail
ailang check --strict-bytecode _smoke.ail
ailang test --package .
HOME=/tmp AILANG_DEV_STDLIB=1 ailang pkg quality --strict .
HOME=/tmp ailang pkg tree
```

## Credits & Inspiration

Timezone and calendar APIs inspired by R `lubridate`, Python `zoneinfo`, `python-dateutil`, and `pendulum`, backed by the IANA Time Zone Database (tzdb) and ISO 8601 week/date conventions.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
