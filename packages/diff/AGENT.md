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
Version 0.2.0: 479 random pairs of texts, with and without a final newline and with 0 to 3 lines of context, were turned into patches. `patch` applied all of them. `git apply` applied all but one, and it also refuses the patch that `diff` writes for that pair (no context, change at the end of the file).

`unifiedDiff` writes a patch that ends in a newline and marks a last line that has none with `\ No newline at end of file`. Hunk headers always print the line count. `diffLines` splits at every `\n`, so a text that ends in a newline has an empty last item there.
```bash
ailang check --package .
ailang check --strict-bytecode diff.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [POSIX.1 (The Open Group Base Specifications)](https://pubs.opengroup.org/onlinepubs/9699919799/) | specification | Unified format | IEEE and The Open Group | [see document](https://pubs.opengroup.org/onlinepubs/9699919799/) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | interface modelled on | unifiedDiff arguments and output layout | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | answers checked against | One six-line example with one line of context, in versions before 0.2.0 | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Publications and standards:

- Wagner, R. A. and Fischer, M. J. (1974). The String-to-String Correction Problem. Journal of the ACM 21(1), 168-173. <https://doi.org/10.1145/321796.321811> — Dynamic programming for edit scripts and common subsequences.

Expected values in the tests: one example from the `diff` program of macOS; the rest are written by hand.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/diff) holds the same list for programs.
