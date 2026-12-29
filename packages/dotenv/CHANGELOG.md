# Changelog

## 0.2.0

- **Breaking:** `.env` keys may no longer start with a digit (`1A=2` is now `Err({ line: 1, message: "invalid key '1A'" })` where 0.1.1 returned `Ok`). Keys may still contain digits after the first character (`A1=2` is fine), and `_`, `.` or `-` are still accepted as the first character. This aligns `sunholo/dotenv` with `sunholo/config`, which already rejected digit-leading keys; the two packages now agree on the `.env` dialect.
- `AGENT.md` documents the key rule and adds a "Choosing between `sunholo/dotenv` and `sunholo/config`" section.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: written by hand; no other program was run.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

Initial release of `sunholo/dotenv`:
- Pure `.env` parser & serializer (`sunholo/dotenv/dotenv`): `DotenvError`, `formatError`, `parseDotenv`, `parseDotenvMap`, `formatDotenv` (comments, `export`, single/double quotes, escape sequences, inline comments).
- Pure INI parser (`sunholo/dotenv/ini`): `parseIni` returning `Map[section, Map[key, value]]`.
- Frozen Python 3 `configparser` / dotenv oracle tests and round-trip properties.
