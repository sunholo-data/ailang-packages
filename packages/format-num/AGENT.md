# sunholo/format_num

Pure number, currency, SI prefix, byte size, ordinal, duration, and compact human-readable formatters (`[effects] max = []`, zero external dependencies).

## Install & Import

```ailang
import pkg/sunholo/format_num/format (
  CurrencyOptions, ByteUnitSystem, DurationParts,
  IEC, SI,
  defaultCurrencyOptions, clampDecimals, isFiniteFloat,
  formatCommaInt, formatComma, formatCommaFixed, formatFixed,
  formatPercent, formatCurrency, formatSi, formatBytes,
  ordinalSuffix, formatOrdinal, splitDurationMs, formatDurationMs,
  formatCompact
)
```

Use record-update syntax for custom currency formatting:

```ailang
let eur = { defaultCurrencyOptions() |
  symbol: "€",
  symbolAfter: true,
  spaceBeforeSymbol: true,
  thousandsSep: ".",
  decimalSep: ","
};
let price = formatCurrency(eur, 1234567.89); -- "1.234.567,89 €"
```

## Public API

### Types

- `type CurrencyOptions = { symbol: string, decimals: int, symbolAfter: bool, spaceBeforeSymbol: bool, thousandsSep: string, decimalSep: string }`
- `type ByteUnitSystem = IEC | SI`
- `type DurationParts = { days: int, hours: int, mins: int, secs: int, millis: int }`

### Functions

- `defaultCurrencyOptions() -> CurrencyOptions ! {}` — USD defaults (`$`, 2 decimals, prefix, `,`/`.`).
- `clampDecimals(decimals: int) -> int ! {}` — clamps to `[0, 1000]`.
- `isFiniteFloat(x: float) -> bool ! {}` — pure IEEE-754 finiteness check (handles `NaN` and `±Inf`).
- `formatCommaInt(n: int) -> string ! {}` — exact 64-bit integer formatting with `,` separators (handles `INT64_MIN`).
- `formatComma(x: float) -> string ! {}` — thousands-separated float (integers `< 1e15` drop trailing decimals).
- `formatCommaFixed(x: float, decimals: int) -> string ! {}` — matches Python `f"{x:,.{d}f}"`.
- `formatFixed(x: float, decimals: int) -> string ! {}` — wraps `std/string.formatFixed` (IEEE-754 round-half-to-even) with clamped decimals.
- `formatPercent(x: float, decimals: int) -> string ! {}` — multiplies by `100.0` and appends `"%"`.
- `formatCurrency(opts: CurrencyOptions, x: float) -> string ! {}` — negative sign placed before symbol/number.
- `formatSi(x: float, decimals: int) -> string ! {}` — scales with SI prefixes `T`, `G`, `M`, `k`, ``, `m`, `u`, `n`, `p`.
- `formatBytes(bytes: int, system: ByteUnitSystem, decimals: int) -> string ! {}` — `IEC` (`1024`: `B`, `KiB`..`EiB`) or `SI` (`1000`: `B`, `KB`..`EB`). Sub-threshold bytes always use 0 decimals.
- `ordinalSuffix(n: int) -> string ! {}` — English suffix (`"st"`, `"nd"`, `"rd"`, `"th"`); handles 11/12/13 and negatives.
- `formatOrdinal(n: int) -> string ! {}` — e.g. `"1st"`, `"2nd"`, `"3rd"`, `"11th"`, `"21st"`.
- `splitDurationMs(ms: int) -> DurationParts ! {}` — Z3-verified decomposition (`requires { ms >= 0 }`).
- `formatDurationMs(ms: int) -> string ! {}` — e.g. `"2h 15m 3s"`, `"450ms"`, `"0ms"`, handles negatives and `INT64_MIN`.
- `formatCompact(x: float, decimals: int) -> string ! {}` — compact `K`/`M`/`B`/`T` notation.

## Effects & Limitations

- `[effects] max = []` — 100% pure, deterministic, no locale/system dependency.
- Rounding uses IEEE-754 exact binary round-half-to-even via `std/string.formatFixed` (matching Python `f"{x:.{d}f}"`, not round-half-away-from-zero).
- Signed zero (`-0.0`) is preserved by `formatFixed` / `formatCommaFixed` (`"-0.00"`), matching Python 3.
- `formatSi` and `formatCompact` do not re-scale across a prefix boundary if rounding pushes `999.99` to `1000.0`.
- `isFiniteFloat` uses pure IEEE-754 `!(isNaN(x)) && !(isNaN(x - x))` until Core-1 `std/math.isFinite` lands.

## Validation

```bash
cd packages/format-num
ailang lock
ailang check --package .
ailang check --strict-bytecode format.ail
ailang test --package .
ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [humanize](https://github.com/python-humanize/humanize) 4.17.0 | interface modelled on | sizes, ordinals, thousands separators and compact numbers | Jason Moiron and contributors | [MIT](https://github.com/python-humanize/humanize/blob/4.17.0/LICENCE) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | interface modelled on | Fixed and comma-grouped output | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | answers checked against | formatFixed, formatCommaFixed and formatPercent for finite values | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Expected values in the tests: Python 3.14.5 number formatting for finite values; the rest are written by hand.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/format-num) holds the same list for programs.
