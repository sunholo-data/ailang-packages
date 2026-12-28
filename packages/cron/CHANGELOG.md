# Changelog

## 0.1.0

Initial release of `sunholo/cron`:
- Pure 5-field cron expression parser (`parse`) supporting `*`, `*/step`, `a-b`, `a-b/step`, `a/step`, comma lists, month/dow names (`JAN`..`DEC`, `SUN`..`SAT`), dow `7` as Sunday, and macros (`@yearly`, `@annually`, `@monthly`, `@weekly`, `@daily`, `@midnight`, `@hourly`).
- Vixie DOM/DOW wildcard semantics in `matchesMs`.
- Fast component-jumping `nextRunMs` and `nextNRunsMs` over UTC milliseconds via `std/datetime`.
- Native frozen Python oracle tests and pure `_smoke.ail`.
