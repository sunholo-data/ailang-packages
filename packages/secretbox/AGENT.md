# sunholo/secretbox — Agent Guide

Layer 1 pure authenticated encryption & KDF envelope (`[effects] max = []`, zero external package dependencies).

**Requires AILANG >=1.8.0 (Core-6 `std/crypto`)** — uses `aesGcmEncrypt`, `aesGcmDecrypt`, `hkdfSha256`, and `pbkdf2Sha256` with explicit nonces, salts, and AAD (zero hidden `Rand` or `Clock` effects).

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

## Credits & Inspiration

Authenticated encryption envelope inspired by Python `cryptography` (Fernet/AEAD), `PyNaCl` `SecretBox`, and R `sodium`, implementing NIST SP 800-38D (AES-256-GCM), RFC 5869 (HKDF-SHA256), RFC 7914 §11 / PKCS#5 PBKDF2-HMAC-SHA256, and RFC 4648 §5 unpadded base64url.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
