# Changelog

## Unreleased

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: one example from Python 3.14.5 `difflib.unified_diff`; the rest are written by hand.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

Initial release of `sunholo/diff`:
- Pure LCS sequence/line/token diff (`DiffOp`, `diffList`, `diffLines`, `diffTokens`).
- `diffStats` summary counts and `applyOps` patch application with mismatch checking.
- Standard `unifiedDiff` formatter with configurable context lines.
- Frozen Python 3 `difflib` oracle tests, round-trip property tests, and pure `_smoke.ail`.
