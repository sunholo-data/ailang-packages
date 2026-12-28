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

## Credits & Inspiration

Parsing and formatting ergonomics inspired by Python `isodate`, `humanize`, and R `lubridate`, following ISO 8601 duration syntax (`PnDTnHnMn.nS`) and HMS timecode formats.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
