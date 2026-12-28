# Changelog

## Unreleased

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: a minute-by-minute search the writing agent wrote with Python's `datetime`; croniter was not run.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

Initial release of `sunholo/cron`:
- Pure 5-field cron expression parser (`parse`) supporting `*`, `*/step`, `a-b`, `a-b/step`, `a/step`, comma lists, month/dow names (`JAN`..`DEC`, `SUN`..`SAT`), dow `7` as Sunday, and macros (`@yearly`, `@annually`, `@monthly`, `@weekly`, `@daily`, `@midnight`, `@hourly`).
- Vixie DOM/DOW wildcard semantics in `matchesMs`.
- Fast component-jumping `nextRunMs` and `nextNRunsMs` over UTC milliseconds via `std/datetime`.
- Native frozen Python oracle tests and pure `_smoke.ail`.
