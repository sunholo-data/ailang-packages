# Changelog

## 0.1.0

Initial release of `sunholo/diff`:
- Pure LCS sequence/line/token diff (`DiffOp`, `diffList`, `diffLines`, `diffTokens`).
- `diffStats` summary counts and `applyOps` patch application with mismatch checking.
- Standard `unifiedDiff` formatter with configurable context lines.
- Frozen Python 3 `difflib` oracle tests, round-trip property tests, and pure `_smoke.ail`.
