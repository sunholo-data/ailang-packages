# Changelog — sunholo/format_num

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: Python 3.14.5 number formatting for finite values; the rest are written by hand.
- No behaviour change.

## 0.1.0

Initial pure Layer 1 release of `sunholo/format_num`:

- Thousands-separator formatting (`formatComma`, `formatCommaInt`, `formatCommaFixed`).
- Fixed-decimal and percent formatting (`formatFixed`, `formatPercent`) using IEEE-754 round-half-to-even (matching Python `f"{x:.{d}f}"`) with safe `clampDecimals` (`0..1000`).
- Configurable currency formatting (`CurrencyOptions`, `defaultCurrencyOptions`, `formatCurrency`) with record-update idiom.
- SI prefix scaling (`formatSi`: `T`, `G`, `M`, `k`, ``, `m`, `u`, `n`, `p`) and compact notation (`formatCompact`: `K`, `M`, `B`, `T`).
- Byte size formatting (`ByteUnitSystem`: `IEC` KiB/MiB/GiB/TiB/PiB/EiB and `SI` KB/MB/GB/TB/PB/EB).
- Ordinal suffixes and formatting (`ordinalSuffix`, `formatOrdinal`) handling 11/12/13 and negatives.
- Duration decomposition and formatting (`DurationParts`, `splitDurationMs`, `formatDurationMs`) with Z3-verified conservation contract.
- Frozen Python 3.14 oracle vectors (including `0.0`, `-0.0`, negatives, `NaN`, `±Inf`, and half-to-even rounding boundaries) plus property tests.
