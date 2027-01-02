# Changelog

## 0.1.3

- Fix: `openString` now validates decrypted bytes with `std/bytes.toStringChecked` (AILANG >= 1.9.0) and rejects non-UTF-8 plaintexts with `Err(InvalidFormat(...))`. Fixes all 3 remaining non-UTF-8 cases in `reference-checks/RESULTS.md` (2205/2205).

## 0.1.2

- `AGENT.md`: the AILANG version needed is 1.7.0, as `ailang.toml` says, not 1.8.0. No behaviour change.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

- Initial Layer 1 pure leaf release (`[effects] max = []`, zero external package dependencies).
- `sunholo/secretbox/secretbox`: pure authenticated encryption envelope and KDF utilities built on Core-6 `std/crypto`.
- Exports `EncryptedBox`, `BoxError`, `boxVersion`, `keySizeBytes`, `nonceSizeBytes`, `tagSizeBytes`, `minPbkdf2Iterations`, `formatBoxError`, `seal`, `open`, `sealString`, `openString`, `encodeBox`, `decodeBox`, `encodeBoxHex`, `decodeBoxHex`, `deriveSubkey`, `derivePasswordKey`, and `derivePasswordKeyBytes`.
- Enforces 32-byte AES-256 keys, 12-byte GCM nonces, versioned wire framing (`sbx1.<b64u(nonce)>.<b64u(ct)>` and hex `0x01 || nonce || ct`), canonical unpadded base64url decoding, and safe PBKDF2 minimum iterations (`>= 100000`) and salt length (`>= 8`).
- Verified against NIST SP 800-38D Test Cases 15 & 16, RFC 5869 Test Cases 1 & 3, RFC 7914 §11 PBKDF2-HMAC-SHA256, and Python 3.14 reference vectors, plus tamper/wrong-AAD/wrong-key/wrong-nonce rejection tests.
