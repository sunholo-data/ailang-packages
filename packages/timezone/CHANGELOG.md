# Changelog

## 0.1.3

- `startOfDayInTz` and `endOfDayInTz` work on days whose midnight or 23:59 is skipped by a clock change. In some zones, such as Sao Paulo until 2018 and the Azores, they returned `Err("invalid calendar date ...")`. The day now starts at the clock change, or ends just before it.
- `startOfDayInTz` returns the first midnight when clocks go back over it. For Casey in 2010, Guam and Saipan in 1969 it returned the second, which could lie after the moment asked about.
- Checked with Python `zoneinfo` for 11,538 moments beside clock changes near midnight since 1900, in 355 zones.
- `parseInTz` is unchanged: `AGENT.md` says when it refuses a skipped time.

## 0.1.2

- `endOfDayInTz` returns the later 23:59:59.999 when clocks go back over the end of the day. It returned the earlier one, which could lie before the moment asked about. Checked with Python `zoneinfo` for 5,000 moments near clock changes in 518 zones.
- `AGENT.md`: the AILANG version needed is 1.7.0, not 1.8.0; which end `businessDaysBetween` counts; known limits of `isDst` and of days whose midnight is skipped.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: Python 3.14.5 `zoneinfo` and `date.isocalendar`; business-day values come from the writing agent's own loop.
- No behaviour change.

## 0.1.0

- Initial Layer 1 pure leaf release (`[effects] max = []`, zero external package dependencies).
- Requires AILANG >= 1.8.0 (Core-5 `std/datetime.{formatWith,parseFormat,formatInTimezone,tzOffsetMs,tzAbbrev,localComponentsInTz,parseInTimezone}`).
- `sunholo/timezone/tz`: `LocalComponents`, `ZonedDateTime`, `IsoWeek`, `convertTz`, `formatInTz`, `parseInTz`, `formatUtc`, `parseUtc`, `offsetMsAt`, `abbrevAt`, `isDst`, `startOfDayInTz`, `endOfDayInTz`, `isoWeek`, `quarter`, `isWeekend`, `businessDaysBetween`, `addBusinessDays`.
- Frozen Python 3.14.5 `zoneinfo` oracle tests covering US/EU DST transitions, Southern Hemisphere DST, half-hour offsets, ISO weeks, quarters, and business-day arithmetic.
