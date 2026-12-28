# Changelog

## 0.1.0

Initial release of `sunholo/path`:
- Pure POSIX path helpers (`sunholo/path/posix`): `isAbsolute`, `normalize`, `join`, `joinAll`, `split`, `dirname`, `basename`, `splitExt`, `ext`, `stem`, `relative`, and `commonPrefix`.
- Pure glob matching (`sunholo/path/glob`): `globMatch` (`*`, `**`, `?`, `[abc]`/`[!a-z]`), `fnmatch`, `containsGlobMeta`, and `globFilter`.
- Frozen Python 3 `posixpath`/`fnmatch` reference oracle tests and algebraic property tests.
