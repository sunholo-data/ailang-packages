# Changelog

## 0.2.2

`.env` keys may now start with a digit and contain `.` and `-` (`fix`):
- `parseDotenv` / `parseDotenvMap` no longer reject keys starting with a digit: `1A=2` parses with key `1A` (`Err("Invalid .env line 1: invalid key '1A'")` before).
- This is the agreed answer with `sunholo/dotenv` 0.1.1 (same joint report) and matches the credited python-dotenv interface; keys are `[A-Za-z0-9_.-]+`.
- `AGENT.md` now documents the key rule and when to use `sunholo/dotenv` instead (typed `DotenvError` vs plain `string` errors).
- No export, signature, or effect changes; `[effects] max` unchanged.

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
