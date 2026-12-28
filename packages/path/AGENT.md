# sunholo/path

Pure POSIX path manipulation and glob matching. Zero external package dependencies and zero effects (`[effects] max = []`).

## Modules

- `sunholo/path/posix` — Forward-slash path normalization, joining, splitting, relative paths, and common prefixes.
- `sunholo/path/glob` — Glob matching (`*`, `**`, `?`, `[abc]`/`[!a-z]`), `fnmatch`, and path filtering.

## Import Paths & Signatures

### `sunholo/path/posix`

```ailang
import pkg/sunholo/path/posix (
  isAbsolute, normalize, join, joinAll,
  split, dirname, basename, splitExt, ext, stem,
  relative, commonPrefix
)
```

| Function | Signature | Semantics |
|----------|-----------|-----------|
| `isAbsolute` | `(string) -> bool` | True if starts with `"/"` |
| `normalize` | `(string) -> string` | Collapses `//`, `.`, `..`; `""` → `"."` |
| `join` | `(string, string) -> string` | If `b` is absolute, returns `normalize(b)` |
| `joinAll` | `([string]) -> string` | Folds `join`; `[]` → `"."` |
| `split` | `(string) -> (string, string)` | POSIX semantics (trailing slashes stripped except root) |
| `dirname` | `(string) -> string` | `dirname("/a/b/") == "/a"`, `dirname("foo") == "."` |
| `basename` | `(string) -> string` | `basename("/a/b/") == "b"`, `basename("/") == "/"` |
| `splitExt` | `(string) -> (string, string)` | Leading dots (`.bashrc`) are not extensions |
| `ext` | `(string) -> string` | Extension including `.`, or `""` |
| `stem` | `(string) -> string` | Basename without final extension |
| `relative` | `(string, string) -> Option[string]` | `None` if mixing absolute and relative |
| `commonPrefix` | `([string]) -> Option[string]` | Longest common directory prefix (`None` on empty/mixed) |

### `sunholo/path/glob`

```ailang
import pkg/sunholo/path/glob (globMatch, fnmatch, containsGlobMeta, globFilter)
```

| Function | Signature | Notes |
|----------|-----------|-------|
| `globMatch` | `(string, string) -> bool` | `*`/`?` do not cross `/`; `**` crosses `/` (`**/` matches zero dirs) |
| `fnmatch` | `(string, string) -> bool` | `*`/`?` match `/` too |
| `containsGlobMeta` | `(string) -> bool` | Checks `*`, `?`, `[` |
| `globFilter` | `(string, [string]) -> [string]` | Preserves input order |

## Validation

```bash
ailang check --package .
ailang check --strict-bytecode posix.ail
ailang check --strict-bytecode glob.ail
ailang test --package .
ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [POSIX.1 (The Open Group Base Specifications)](https://pubs.opengroup.org/onlinepubs/9699919799/) | specification | Trailing-slash behaviour, * ? and bracket patterns | IEEE and The Open Group | [see document](https://pubs.opengroup.org/onlinepubs/9699919799/) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | interface modelled on | normalize, join, splitExt, stem, relative, fnmatch names and general behaviour | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/path) holds the same list for programs.
