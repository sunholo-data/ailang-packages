# Changelog

## Unreleased

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: plain arithmetic, mostly by hand.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

Initial release of `sunholo/duration`:
- Pure signed-millisecond `Duration` type with `zero`, `fromMs`, `fromSeconds`, `totalMs`, `totalSeconds`.
- Arithmetic helpers: `add`, `sub`, `scale`, `scaleInt`, `negate`, `abs`, `compare`.
- Strict parsers: `parseIso8601` (supporting `P[nW][nD][T[nH][nM][n[.frac]S]]` with optional sign and `,`/`.` decimal) and `parseHms` (supporting `[+-]HH:MM:SS[.frac]`).
- Formatters: `toIso8601`, `toHms`, `toHuman`.
- Native oracle tests, round-trip property tests, and pure `_smoke.ail`.
