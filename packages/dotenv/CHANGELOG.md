# Changelog

## 0.1.2

- `AGENT.md` states the key rule and says when to use `sunholo/config` instead. New test for keys that start with a digit. No behaviour change.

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
