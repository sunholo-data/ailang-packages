# sunholo/secretbox — Agent Guide

Layer 1 pure authenticated encryption & KDF envelope (`[effects] max = []`, zero external package dependencies).

This is **not** the NaCl/libsodium `secretbox` construction and cannot exchange boxes with it: it uses AES-256-GCM with a 12-byte nonce and its own `sbx1.` text format. Never reuse a nonce with the same key.

**Requires AILANG >=1.9.0 (`std/crypto`, `std/bytes.toStringChecked`)** — uses `aesGcmEncrypt`, `aesGcmDecrypt`, `hkdfSha256`, and `pbkdf2Sha256` with explicit nonces, salts, and AAD (zero hidden `Rand` or `Clock` effects).

`openString` returns `Err(InvalidFormat(_))` when the decrypted bytes are not valid UTF-8. Use `open` for binary data.

## Import Paths

```ailang
import pkg/sunholo/secretbox/secretbox (
  EncryptedBox, BoxError,
  InvalidKeyLength, InvalidNonceLength, InvalidVersion, InvalidFormat, DecryptionFailed, InvalidKdfParams,
  boxVersion, keySizeBytes, nonceSizeBytes, tagSizeBytes, minPbkdf2Iterations,
  formatBoxError,
  seal, open, sealString, openString,
  encodeBox, decodeBox, encodeBoxHex, decodeBoxHex,
  deriveSubkey, derivePasswordKey, derivePasswordKeyBytes
)
```

## Key Types

- `EncryptedBox = { version: int, nonce: bytes, ciphertext: bytes }`
  - `version` is `1` (`boxVersion()`).
  - `nonce` is strictly 12 bytes (`nonceSizeBytes()`).
  - `ciphertext` is `ct || tag16` (at least 16 bytes for GCM authentication tag).
- `BoxError`:
  - `InvalidKeyLength(int)` — AES key was not 32 bytes.
  - `InvalidNonceLength(int)` — GCM nonce was not 12 bytes.
  - `InvalidVersion(int)` — unsupported envelope version (expected `1`).
  - `InvalidFormat(string)` — malformed base64url/hex wire encoding.
  - `DecryptionFailed(string)` — truncated ciphertext or GCM authentication failure (wrong key, nonce, AAD, or tampered bytes).
  - `InvalidKdfParams(string)` — out-of-bounds HKDF length or PBKDF2 iterations/salt/key length.

## Wire Formats

- Base64url (`encodeBox` / `decodeBox`): `"sbx1.<b64u(nonce12)>.<b64u(ciphertext)>` using unpadded RFC 4648 §5 base64url. `decodeBox` rejects padding (`=`), wrong prefix/segment count, non-canonical trailing bits, wrong nonce length, and ciphertext shorter than 16 bytes.
- Hex (`encodeBoxHex` / `decodeBoxHex`): lowercase hex encoding of `0x01 || nonce12 || ciphertext`.

## Security Notes

- **Never reuse a `(key, nonce)` pair** for distinct messages under AES-GCM. Generate fresh 12-byte nonces in the effectful host layer (`! {Rand}`) and pass them explicitly into `seal`/`sealString`.
- `derivePasswordKey` enforces `iterations >= 100000 && iterations <= 10000000` and `length(salt) >= 8`, returning a 32-byte AES-256 key.
- `deriveSubkey` wraps RFC 5869 HKDF-SHA256 and enforces `1 <= outLen <= 8160`.

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode secretbox.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp AILANG_DEV_STDLIB=1 ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [PyNaCl](https://github.com/pyca/pynacl) 1.6.2 | interface modelled on | The name and the idea of one sealed box per key and nonce; different algorithm and format | The PyNaCl developers | [Apache-2.0](https://github.com/pyca/pynacl/blob/1.6.2/LICENSE) |
| [Go standard library](https://go.dev/) | answers checked against | AES-256-GCM outputs | The Go Authors | [BSD-3-Clause](https://go.dev/LICENSE) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | answers checked against | PBKDF2 and HKDF outputs | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Publications and standards:

- Dworkin, M. (2007). Recommendation for Block Cipher Modes of Operation: Galois/Counter Mode (GCM) and GMAC. NIST Special Publication 800-38D. <https://doi.org/10.6028/NIST.SP.800-38D> — AES-GCM.
- McGrew, D. A. & Viega, J. The Galois/Counter Mode of Operation (GCM). Submission to NIST. — AES-256-GCM test cases 15 and 16.
- Krawczyk, H. & Eronen, P. (2010). HMAC-based Extract-and-Expand Key Derivation Function (HKDF). RFC 5869, IETF. <https://www.rfc-editor.org/rfc/rfc5869> — HKDF-SHA256 and test cases 1 and 3.
- Moriarty, K. (ed.), Kaliski, B. & Rusch, A. (2017). PKCS #5: Password-Based Cryptography Specification Version 2.1. RFC 8018, IETF. <https://www.rfc-editor.org/rfc/rfc8018> — PBKDF2.
- Josefsson, S. (2006). The Base16, Base32, and Base64 Data Encodings. RFC 4648, IETF. <https://www.rfc-editor.org/rfc/rfc4648> — base64url text form.

Expected values in the tests: the Go standard library for AES-256-GCM, and Python `hashlib` and `hmac` for PBKDF2 and HKDF.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/secretbox) holds the same list for programs.
