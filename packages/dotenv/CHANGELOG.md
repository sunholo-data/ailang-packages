# Changelog

## 0.1.0

Initial release of `sunholo/dotenv`:
- Pure `.env` parser & serializer (`sunholo/dotenv/dotenv`): `DotenvError`, `formatError`, `parseDotenv`, `parseDotenvMap`, `formatDotenv` (comments, `export`, single/double quotes, escape sequences, inline comments).
- Pure INI parser (`sunholo/dotenv/ini`): `parseIni` returning `Map[section, Map[key, value]]`.
- Frozen Python 3 `configparser` / dotenv oracle tests and round-trip properties.
