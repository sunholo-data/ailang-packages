# Changelog — sunholo/semver

## 0.2.0

- New checked range API: `validRange(range) -> Result[(), SemVerError]` reports whether a range expression is well-formed, and `satisfiesChecked(v, range) -> Result[bool, SemVerError]` returns the same answer as `satisfies` or `Err(InvalidRange(msg))` naming the first bad part (e.g. `invalid comparator '>=banana'`), including `empty range` and `empty OR clause '...'` cases. `satisfies` is unchanged: malformed comparators still evaluate to `false` there.
- `AGENT.md` now documents the 64-bit numeric component limit: `major`, `minor` and `patch` are 64-bit signed integers, so `parse` refuses components above `9223372036854775807` (reported by a user: SemVer 2.0.0's grammar has no upper bound and python-semver accepts such versions; changing the field types would break every consumer).
- `parse` now says `numeric component too large in '...'` instead of the generic `invalid numeric core in '...'` when a component exceeds the 64-bit range.
- `compare` now orders numeric prerelease identifiers of any size by numeric precedence (length, then lexicographic) instead of falling back to lexicographic ordering when the identifier overflows `stringToInt` (e.g. `1.0.0-10000000000000000000` vs `1.0.0-9999999999999999999`).
- Tests cover both behaviours.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on, with third-party notices.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: examples from the SemVer 2.0.0 specification; the rest are written by hand.

## 0.1.0

Initial pure Layer 1 release of `sunholo/semver`:

- `SemVer` record (`major`, `minor`, `patch`, `prerelease`, `build`) and `SemVerError` ADT (`deriving (Eq)`).
- Strict SemVer 2.0.0 `parse` (rejects leading `v`, leading zeros, empty/invalid identifiers) and `format`.
- Full SemVer 2.0.0 `compare` (`-1 | 0 | 1`) ignoring build metadata, handling numeric vs alphanumeric prerelease precedence.
- Z3-verified `isValid`, `makeVersion`, `bumpMajor`, `bumpMinor`, `bumpPatch`.
- Constraint matcher `satisfies` (`=`, `>`, `>=`, `<`, `<=`, `^`, `~`, `*`, comma/space AND, `||` OR) and `maxSatisfying`.
- Frozen SemVer 2.0.0 specification oracle tests and total-order property tests.
