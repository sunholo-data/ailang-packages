# Internal feedback report: `openString` returns `Ok` for non-UTF-8 plaintext

Filed from user feedback submitted via `mcp.ailang.sunholo.com/submit_feedback`.
No `auto:` prefix on the submission category — filed internally only, no public
action taken.

## User's report (verbatim)

> secretbox 0.1.2 on AILANG v1.8.0. openString returns Ok when the decrypted
> bytes are not valid UTF-8. Seen with the plaintext bytes ff fe, 6f 6b 80 and
> ed a0 80, sealed with Python's cryptography using a valid key and tag. The
> result is a string that is not valid text. Decryption and authentication are
> right: every tampered box in the checks was refused.
>
> Ask: return an Err for such bytes, and say in AGENT.md to use open for binary
> data. AILANG main has std/bytes.toStringChecked, which returns Err for bytes
> that are not UTF-8, but it is not in v1.8.0. So either wait for that release
> and raise the minimum version, or document the behaviour now.

## Triage: category bug — CONFIRMED

Confirmed against the installed AILANG v1.8.0 (commit 62b6b16) with a local
seal → openString roundtrip on the user's exact byte sequences
(`ff fe`, `6f 6b 80`, `ed a0 80`):

- `seal` → `open` (binary API): byte-exact roundtrip, passes. Decryption and
  authentication are correct, as the user observed.
- `openString` on the same boxes: returns `Ok` in every case — never `Err`.
  This is the reported bug.
- Nuance worth recording: inside AILANG v1.8.0, `bytes.toString` /
  `bytes.fromString` round-trip these byte values losslessly as codepoints, so
  the `Ok` string is not silently corrupted *within* AILANG — but it is a
  string that is not valid UTF-8 text, and it is lossy/garbled the moment it
  crosses into any UTF-8-strict consumer (the user's host language). The user's
  symptom is real and the API contract is misleading: `sealString` is documented
  as the UTF-8 pairing of `openString`, so `openString` returning `Ok` for
  non-UTF-8 plaintext breaks the pairing.

## Root cause

`openString` in `secretbox.ail` does:

```ailang
match open(key32, box, fromString(aad)) {
  Ok(pt) => Ok(toString(pt)),   -- std/bytes.toString has no UTF-8 validity check
  ...
}
```

`std/bytes.toString` in v1.8.0 decodes without validation. AILANG main has
`std/bytes.toStringChecked -> Result[string, string]`, which would make the
correct fix a one-liner:

```ailang
match open(key32, box, fromString(aad)) {
  Ok(pt) =>
    match toStringChecked(pt) {
      Ok(s) => Ok(s),
      Err(_) => Err(DecryptionFailed("plaintext is not valid UTF-8; use open for binary data"))
    },
  Err(e) => Err(e)
}
```

It is not available in v1.8.0, so the fix cannot land without raising
`ailang >=` above the installed version.

## Recommended paths forward (user offered both; team to decide)

1. **Wait for `std/bytes.toStringChecked` to ship**, then bump the package's
   `ailang` minimum in `ailang.toml`, switch `openString` to it, add regression
   tests for `ff fe`, `6f 6b 80`, `ed a0 80`, and publish as a `fix`. This is
   the real fix.
2. **Document now** (no behaviour change, no version bump): AGENT.md states
   that `openString` requires the plaintext to be valid UTF-8 and does not
   check it — non-UTF-8 plaintext yields a `string` that is not valid text —
   and directs binary users to `open`/`seal`. When option 1 lands, the
   behaviour changes to `Err(DecryptionFailed(...))` and the doc note is
   updated.

Option 2 is safe to do immediately; option 1 is gated on the toolchain
release. A changelog-visible behaviour note should accompany either.

## Repro

Probe (sealed in `.ailang-scratch/repro.ail`, pure tests due to the package
effect ceiling): `ailang test .ailang-scratch/repro.ail`

- `roundtripPreservesBytes` — 3/3 pass (binary API is byte-exact)
- `openStringRoundtrips` — 3/3 pass (pairing survives within AILANG codepoints)
- `openStringRejectsNonUtf8` — 0/3 pass (**the bug**: `Ok` returned, never `Err`)
