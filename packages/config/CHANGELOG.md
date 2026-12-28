# Changelog

## 0.2.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- No behaviour change.

## 0.2.0

Added typed environment parsers, multi-error validation, and pure `.env` text parsing while keeping `[effects] max = ["Env"]`:
- Preserved existing `requireEnv`, `optionalEnv`, and `requireAll` signatures.
- Added `requireInt`, `optionalInt`, `requireFloat`, `optionalFloat`, `requireBool`, `optionalBool`, `requireEnum`, and `requireCsvList` to `sunholo/config/loader`.
- Added `requireAllErrors` (`! {Env}`) and pure `validateAll` to collect all missing/invalid errors instead of stopping at the first failure.
- Added pure `sunholo/config/parse` module (`parseIntValue`, `parseFloatValue`, `parseBoolValue`, `parseEnumValue`, `parseCsvListValue`, `validateAll`, `parseDotenv`, `parseDotenvMap`) so `.env` parsing requires zero `FS` capability.
- Added native unit/property tests (`parse_test.ail`), `_smoke.ail`, and `[release] kind = "feature"`.

## 0.1.2

Baseline `Env`-only config loader (`requireEnv`, `optionalEnv`, `requireAll`).
