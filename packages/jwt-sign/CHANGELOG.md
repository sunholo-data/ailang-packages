# Changelog

## 0.2.0

**Security hardening. HMAC keys shorter than RFC 7518 section 3.2 allows are now refused.**

- `signHs256` and `verifyHs256` need a key of at least 32 bytes, `signHs512` and `verifyHs512` at least 64. Before, any key but an empty one was accepted, even of 1 byte. A short key can be guessed offline from a single token.
- Shorter keys give `Err(InvalidFormat(_))` with the length in the message.
- **To upgrade:** if your key is too short, make a new random one and issue new tokens. Tokens signed with the old key can no longer be verified with this package.
- `AGENT.md` gives the key lengths and the right ailang version (1.7.0 or later).

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- No behaviour change.

## 0.1.0

- Initial Layer 1 pure leaf release (`[effects] max = []`, zero external package dependencies).
- `sunholo/jwt_sign/jwt_sign`: pure RFC 7515/7519/8037 JWT signing and strict verification built on Core-6 `std/crypto` and Core-5 `std/json.decodeStrict`.
- Exports `JwtAlg` (`HS256 | HS512 | EdDSA`), `JwtError`, `VerifiedJwt`, `algName`, `parseAlg`, `formatJwtError`, `base64UrlEncode`, `base64UrlDecode`, `base64UrlEncodeString`, `base64UrlDecodeString`, `signHs256`, `signHs512`, `signEdDsa`, `verifyHs256`, `verifyHs512`, and `verifyEdDsa`.
- Enforces strict `alg` header pinning (rejects `alg: none` and algorithm-confusion attacks), rejects `crit` header extensions, verifies HMAC signatures with `std/crypto.constantTimeEqual`, verifies signatures before parsing claims, rejects duplicate JSON keys/claims at any nesting depth via `std/json.decodeStrict`, rejects non-canonical or padded base64url, and checks `exp`/`nbf` against explicit `nowSec: int`.
- Verified against RFC 7515 §A.1.1 (HS256), RFC 8037 §A.1/§A.4 (EdDSA), and Python 3.14 / Go reference vectors, plus tamper, alg-confusion, duplicate-claim, and expiry property tests.
