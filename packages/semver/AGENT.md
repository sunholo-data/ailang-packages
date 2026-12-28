# sunholo/semver

Pure SemVer 2.0.0 parser, formatter, comparator, bumper, and constraint range matcher (`[effects] max = []`, zero external dependencies).

## Install & Import

```ailang
import pkg/sunholo/semver/semver (
  SemVer, SemVerError, InvalidVersion, InvalidRange,
  isValid, makeVersion, parse, format, compare,
  bumpMajor, bumpMinor, bumpPatch, satisfies, maxSatisfying
)
```

## Public API

- `type SemVer = { major: int, minor: int, patch: int, prerelease: [string], build: [string] }`
- `type SemVerError = InvalidVersion(string) | InvalidRange(string)`
- `isValid(v: SemVer) -> bool ! {}` — `major >= 0 && minor >= 0 && patch >= 0`.
- `makeVersion(major: int, minor: int, patch: int) -> Result[SemVer, SemVerError] ! {}`
- `parse(raw: string) -> Result[SemVer, SemVerError] ! {}` — strict SemVer 2.0.0 (rejects leading `v`, leading zeros, invalid identifier characters, empty segments).
- `format(v: SemVer) -> string ! {}`
- `compare(a: SemVer, b: SemVer) -> int ! {}` — `-1 | 0 | 1`; ignores build metadata; implements full §11.4.2 prerelease precedence.
- `bumpMajor(v: SemVer) -> SemVer ! {}`, `bumpMinor`, `bumpPatch` — Z3-verified; clears prerelease and build metadata.
- `satisfies(v: SemVer, range: string) -> bool ! {}` — supports `=`, `>`, `>=`, `<`, `<=`, `^`, `~`, `*`/`x`/`X`, bare exact version, comma/space AND, and `||` OR.
- `maxSatisfying(versions: [SemVer], range: string) -> Option[SemVer] ! {}`

## Effects & Limitations

- `[effects] max = []` — 100% pure, deterministic.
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

## Credits & Inspiration

Version parsing, prerelease precedence, bumping, and range matching follow **Semantic Versioning 2.0.0 (`semver.org`)** and are inspired by **Python `packaging.version`** and **node-semver**.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
