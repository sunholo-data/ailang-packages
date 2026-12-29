# sunholo/timezone — Agent Guide

Layer 1 pure IANA timezone and calendar utilities (`[effects] max = []`, zero external package dependencies).

Requires AILANG >= 1.7.0 (`std/datetime.{formatWith,parseFormat,formatInTimezone,tzOffsetMs,tzAbbrev,localComponentsInTz,parseInTimezone}`).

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
- `businessDaysBetween` and `addBusinessDays` use Monday–Friday (no holiday calendars). `businessDaysBetween` counts the end date and not the start date; `numpy.busday_count` does the reverse.
- `isDst` can be wrong in a year when a zone changed its standard offset, such as Kathmandu in 1986 or Lord Howe in 1981.
- `startOfDayInTz` and `endOfDayInTz` give the first and last moment of the day. When clocks go forward over midnight, the day starts at the clock change, for example at 01:00, or the day before ends just before it. When clocks go back over midnight, they give the first 00:00:00.000 and the last 23:59:59.999.
- `parseInTz` is `std/datetime.parseInTimezone`. Up to ailang 1.8.0 that refuses a skipped midnight in some zones, such as Sao Paulo until 2018, with `Err("invalid calendar date ...")`.

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode tz.ail
ailang check --strict-bytecode _smoke.ail
ailang test --package .
HOME=/tmp AILANG_DEV_STDLIB=1 ailang pkg quality --strict .
HOME=/tmp ailang pkg tree
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [IANA Time Zone Database](https://www.iana.org/time-zones) | data from | Zone rules, supplied by the AILANG runtime and not by this package | Paul Eggert, Tim Parenti and contributors | [public domain](https://data.iana.org/time-zones/tzdb/LICENSE) |
| [lubridate (R)](https://cran.r-project.org/package=lubridate) 1.9.5 | general inspiration | Range of calendar helpers | Vitalie Spinu, Garrett Grolemund, Hadley Wickham | [MIT](https://cran.r-project.org/package=lubridate) |
| [Pendulum](https://github.com/python-pendulum/pendulum) 3.3.0 | general inspiration | Zoned date-time value and start/end of day helpers | Sébastien Eustace | [MIT](https://github.com/python-pendulum/pendulum/blob/3.3.0/LICENSE) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | answers checked against | offsets, DST changes and ISO weeks | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Publications and standards:

- ISO 8601. Date and time - Representations for information interchange. International Organization for Standardization. — Week date definition.

Expected values in the tests: Python 3.14.5 `zoneinfo` and `date.isocalendar`; business-day values come from the writing agent's own loop.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/timezone) holds the same list for programs.
