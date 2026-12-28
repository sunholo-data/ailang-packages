# sunholo/diff

## When to use this package
Pure LCS line/token diff, unified diff formatting, diff statistics, and patch round-trip verification (`[effects] max = []`, 0 external dependencies).

## Quick start
```ailang
import pkg/sunholo/diff/diff (
  DiffOp, Equal, Insert, Delete, DiffStats,
  diffList, diffLines, diffTokens, diffStats, applyOps, unifiedDiff
)

let ops = diffLines("alpha\nbeta", "alpha\nBETA");
let stats = diffStats(ops);
let patch = unifiedDiff("alpha\nbeta", "alpha\nBETA", "a.txt", "b.txt", 1);
```

## Exported types & functions (`sunholo/diff/diff`)
- Types: `DiffOp` (`Equal(string) | Insert(string) | Delete(string)`), `DiffStats` (`{ equal: int, inserted: int, deleted: int }`).
- `diffList(oldItems: [string], newItems: [string]) -> [DiffOp]`
- `diffLines(oldText: string, newText: string) -> [DiffOp]`
- `diffTokens(oldText: string, newText: string) -> [DiffOp]`
- `diffStats(ops: [DiffOp]) -> DiffStats`
- `applyOps(base: [string], ops: [DiffOp]) -> Result[[string], string]`
- `unifiedDiff(oldText: string, newText: string, fromLabel: string, toLabel: string, contextLines: int) -> string`

## Validation
Matches Python 3 `difflib.unified_diff` oracle vectors.
```bash
ailang check --package .
ailang check --strict-bytecode diff.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits & Inspiration

Diff operations, patch round-tripping, and unified output formatting are inspired by **Python `difflib`**, **R waldo**, and the **POSIX unified diff** format, using prefix/suffix trimming and bottom-up **LCS dynamic programming** for exact minimal edit scripts.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
