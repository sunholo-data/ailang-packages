# Changelog

## 0.8.0

Atomic counters, and the emulator.

- `client.incrementFields(collection, docId, [{field, by}])` and
  `incrementSubFields(...)`: add to integer fields in one `:commit` with
  server-side `increment` transforms and return each field's value AFTER the
  add (`[{field, value}]`, from `transformResults`). Concurrent callers never
  lose an update, which a `getDoc` then `setDoc` does, and the returned value
  makes "increment, then refuse and refund if over the limit" a sound quota
  check. Missing documents and fields count from 0. A short, missing or
  non-integer result is an `Err`, never a guessed value.
- `FIRESTORE_EMULATOR_HOST` (the variable Google's client libraries read):
  when set, every call goes to that emulator over http with the emulator's
  `owner` token instead of ADC. Run with `--net-allow-http --net-allow-localhost`.
  `query.runQuery` now builds its URL and headers through `client.baseUrl` and
  `client.authHeaders` (newly exported) instead of its own copies, so a query
  can never reach production while everything else talks to the emulator. Its
  auth error now reads "Firestore auth error: ..." like the rest of the client.
- `tests/increment_emulator.sh`: K processes x N increments against the
  emulator; passes only if the count is exactly K*N and the returned values
  are exactly 1..K*N once each, and only if the same load done as
  read-then-set LOSES updates (proving the run was concurrent at all).
  16x20: 320/320 atomic; read-then-set kept 33-37 of 320.
- `firestoreZipValues`' recursion base carries `@allow_empty_ok` (the registry's
  STRICT_FALLBACK_001 refused the first upload; the empty Ok never escapes).

## 0.7.3

Fix STRICT_FALLBACK_001 (empty-Ok in Result-returning matches) that broke
compilation on ailang v0.39.5+, blocking every consumer package.

- `client.listDocs`: the missing-`documents` branch keeps returning an empty
  array, now annotated `@allow_empty_ok` — Firestore's list response omits the
  `documents` field when the collection is empty, so an empty array is the
  by-spec success, not a masked failure.
- `query.parseQueryResponse`: a runQuery body that is not a JSON array is a
  malformed response — return a descriptive `Err` instead of masking it as an
  empty result set.
