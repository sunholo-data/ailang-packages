# sunholo/semver

Pure SemVer 2.0.0 parser, formatter, comparator, bumper, and constraint range matcher (`[effects] max = []`, zero external dependencies).

## Install & Import

```ailang
import pkg/sunholo/semver/semver (
  SemVer, SemVerError, InvalidVersion, InvalidRange,
  isValid, makeVersion, parse, format, compare,
  bumpMajor, bumpMinor, bumpPatch, satisfies, satisfiesChecked, validRange, maxSatisfying
)
```

## Public API

- `type SemVer = { major: int, minor: int, patch: int, prerelease: [string], build: [string] }`
- `type SemVerError = InvalidVersion(string) | InvalidRange(string)`
- `isValid(v: SemVer) -> bool ! {}` — `major >= 0 && minor >= 0 && patch >= 0`.
- `makeVersion(major: int, minor: int, patch: int) -> Result[SemVer, SemVerError] ! {}`
- `parse(raw: string) -> Result[SemVer, SemVerError] ! {}` — strict SemVer 2.0.0 (rejects leading `v`, leading zeros, invalid identifier characters, empty segments). Numeric components above the 64-bit signed integer maximum (`9223372036854775807`) are rejected with `numeric component too large ...` — see Limitations.
- `format(v: SemVer) -> string ! {}`
- `compare(a: SemVer, b: SemVer) -> int ! {}` — `-1 | 0 | 1`; ignores build metadata; implements full §11.4.2 prerelease precedence.
- `bumpMajor(v: SemVer) -> SemVer ! {}`, `bumpMinor`, `bumpPatch` — Z3-verified; clears prerelease and build metadata.
- `satisfies(v: SemVer, range: string) -> bool ! {}` — supports `=`, `>`, `>=`, `<`, `<=`, `^`, `~`, `*`/`x`/`X`, bare exact version, comma/space AND, and `||` OR.
- `satisfiesChecked(v: SemVer, range: string) -> Result[bool, SemVerError] ! {}` — same answer as `satisfies` on a well-formed range; `Err(InvalidRange(msg))` names the first bad part (e.g. `invalid comparator '>=banana'`) for a malformed range, an `empty range`, or an `empty OR clause`.
- `validRange(range: string) -> Result[(), SemVerError] ! {}` — range check without matching a version; same `InvalidRange` reporting.
- `maxSatisfying(versions: [SemVer], range: string) -> Option[SemVer] ! {}`

## Effects & Limitations

- `[effects] max = []` — 100% pure, deterministic.
- **64-bit numeric component limit**: `major`, `minor` and `patch` are 64-bit signed integers, so numeric components above `9223372036854775807` are refused by `parse` (e.g. `9223372036854775808.0.0`) with `numeric component too large in '...' (major, minor and patch are 64-bit signed integers; max 9223372036854775807)`. The SemVer 2.0.0 grammar itself has no upper bound and implementations such as python-semver accept such versions; we cannot represent them without changing the field types, which would break every consumer. Numeric prerelease and build identifiers of any size (e.g. `1.0.0-99999999999999999999`) still parse and compare correctly, because those fields are strings.
- `parse` is strict SemVer 2.0.0 (`v1.2.3` is rejected). Comparators in `satisfies` strip an optional leading `v`.
- Hyphen ranges (`1.0.0 - 2.0.0`) and partial X-ranges (`1.2.x`) are not yet implemented; use `>=1.0.0 <=2.0.0` and `~1.2.0`.

## Validation

```bash
cd packages/semver
ailang lock
ailang check --package .
ailang check --strict-bytecode semver.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Semantic Versioning specification](https://semver.org/spec/v2.0.0.html) 2.0.0 | specification | Version grammar, precedence rules and some test examples | Tom Preston-Werner | [CC-BY-3.0](https://semver.org/spec/v2.0.0.html) |
| [node-semver](https://github.com/npm/node-semver) 5.7.3 | interface modelled on | Range operators ^ ~ \|\| *, and the names satisfies and maxSatisfying | Isaac Z. Schlueter and Contributors | [ISC](https://github.com/npm/node-semver/blob/v5.7.3/LICENSE) |

Publications and standards:

- Preston-Werner, T. Semantic Versioning 2.0.0. <https://semver.org/spec/v2.0.0.html> — grammar, section 11 precedence, examples.

Expected values in the tests: examples from the SemVer 2.0.0 specification; the rest are written by hand.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/semver) holds the same list for programs.

## Third-party notices

### Semantic Versioning 2.0.0

`semver_test.ail` reproduces a few version examples from the specification by Tom Preston-Werner, licensed under Creative Commons CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/).
