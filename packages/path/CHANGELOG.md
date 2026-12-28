# Changelog

## Unreleased

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: written by hand; no other program was run.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

Initial release of `sunholo/path`:
- Pure POSIX path helpers (`sunholo/path/posix`): `isAbsolute`, `normalize`, `join`, `joinAll`, `split`, `dirname`, `basename`, `splitExt`, `ext`, `stem`, `relative`, and `commonPrefix`.
- Pure glob matching (`sunholo/path/glob`): `globMatch` (`*`, `**`, `?`, `[abc]`/`[!a-z]`), `fnmatch`, `containsGlobMeta`, and `globFilter`.
- Frozen Python 3 `posixpath`/`fnmatch` reference oracle tests and algebraic property tests.
