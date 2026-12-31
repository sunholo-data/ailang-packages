# Changelog

## 0.1.3

- `openString` returns `Err(InvalidFormat(_))` when the decrypted bytes are not valid UTF-8. Before, it returned `Ok` with a string that is not valid text. Use `open` for binary data. Boxes made by `sealString` are not affected.
- Requires AILANG 1.9.0, for `std/bytes.toStringChecked`.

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
