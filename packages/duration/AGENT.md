# sunholo/duration

## When to use this package
Pure ISO-8601 duration (`P1DT2H30M15.5S`) and HMS timecode (`02:15:30`, `02:15:30.500`) parsing, signed-millisecond arithmetic, and formatting (`[effects] max = []`, 0 external dependencies).

## Quick start
```ailang
import pkg/sunholo/duration/duration (
  parseIso8601, parseHms, add, sub, scale, totalMs, totalSeconds,
  toIso8601, toHms, toHuman
)

let d1 = parseIso8601("P1DT2H30M15.5S");
let d2 = parseHms("01:02:03.250");
```

## Exported types & functions (`sunholo/duration/duration`)
- Type: `Duration` (`{ ms: int }`).
- Constructors & accessors: `zero`, `fromMs`, `fromSeconds`, `totalMs`, `totalSeconds`.
- Arithmetic: `add`, `sub`, `scale`, `scaleInt`, `negate`, `abs`, `compare`.
- Parsing: `parseIso8601`, `parseHms`.
- Formatting: `toIso8601`, `toHms`, `toHuman`.

## Notes
- Calendar units `Y` (years) and `M` (months) before `T` are rejected by `parseIso8601` because they have no fixed millisecond length.
- Fractional seconds support arbitrary digits and round half-away-from-zero at the millisecond place without floating-point drift.
- `toIso8601` and `toHms` round-trip exactly for all `Duration` values.
- `parseHms` accepts multi-digit hours (e.g. `"26:15:30"`) and requires minutes and seconds in `0..59`.

## Validation
```bash
ailang check --package .
ailang check --strict-bytecode duration.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [isodate](https://github.com/gweis/isodate) 0.7.2 | general inspiration | Parse and format ISO durations | Gerhard Weis, Hugo van Kemenade and contributors | [BSD-3-Clause](https://github.com/gweis/isodate/blob/0.7.2/LICENSE) |
| [lubridate (R)](https://cran.r-project.org/package=lubridate) 1.9.5 | general inspiration | A duration as an exact length, apart from calendar periods | Vitalie Spinu, Garrett Grolemund, Hadley Wickham | [MIT](https://cran.r-project.org/package=lubridate) |

Expected values in the tests: plain arithmetic, mostly by hand.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/duration) holds the same list for programs.
