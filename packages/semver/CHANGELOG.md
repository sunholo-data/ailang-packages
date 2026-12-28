# Changelog — sunholo/semver

## Unreleased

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
