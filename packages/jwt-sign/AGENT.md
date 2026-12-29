# sunholo/jwt_sign — Agent Guide

Layer 1 pure JWT signing & strict verification (`[effects] max = []`, zero external package dependencies).

**Requires AILANG >=1.7.0** — all functions are 100% pure (`! {}`) with explicit keys and `nowSec: int` timestamps (zero hidden `Clock` or `Rand` effects).

## Import Paths

```ailang
import pkg/sunholo/jwt_sign/jwt_sign (
  JwtAlg, HS256, HS512, EdDSA,
  JwtError, InvalidFormat, InvalidHeader, InvalidClaims, UnsupportedAlg, BadSignature, Expired, NotYetValid,
  VerifiedJwt,
  algName, parseAlg, formatJwtError,
  base64UrlEncode, base64UrlDecode, base64UrlEncodeString, base64UrlDecodeString,
  signHs256, signHs512, signEdDsa,
  verifyHs256, verifyHs512, verifyEdDsa
)
```

## Key Types

- `JwtAlg = HS256 | HS512 | EdDSA`
- `JwtError = InvalidFormat(string) | InvalidHeader(string) | InvalidClaims(string) | UnsupportedAlg(string) | BadSignature | Expired(int) | NotYetValid(int)`
- `VerifiedJwt = { alg: JwtAlg, headerJson: Json, claims: Json, rawHeader: string, rawPayload: string }`

## Security Properties

- **Algorithm pinning**: `verifyHs256`, `verifyHs512`, and `verifyEdDsa` each require the decoded header `alg` to match the exact expected algorithm; `alg: "none"`, `"RS256"`, or mismatched algorithms (e.g., an `HS256` token presented to `verifyEdDsa`) return `Err(UnsupportedAlg(_))`.
- **Key length**: HMAC keys must be at least as long as the hash (RFC 7518 §3.2): 32 bytes for HS256, 64 for HS512. Shorter ones give `Err(InvalidFormat(_))`, on signing and on verifying. Use random bytes, for example `openssl rand -base64 64`, not a password: length alone does not make a password safe.
- **Constant-time HMAC verification**: `verifyHs256` and `verifyHs512` compare canonical base64url MACs via `std/crypto.constantTimeEqual`.
- **Strict JSON decoding**: headers and claims are decoded via Core-5 `std/json.decodeStrict`, rejecting duplicate object keys/claims at any nesting depth, trailing garbage, invalid UTF-8, and non-RFC-8259 syntax.
- **Canonical base64url**: `base64UrlDecode` enforces RFC 4648 §5 unpadded encoding and rejects padding (`=`), whitespace, and non-canonical trailing bits.
- **Signature-before-claims**: signature verification runs before decoding payload claims to avoid unauthenticated claims parsing.
- **Critical header rejection**: headers containing `"crit"` are rejected with `Err(InvalidHeader(_))` per RFC 7515 §4.1.11.
- **Explicit clock**: `exp` (`nowSec >= exp` -> `Expired`) and `nbf` (`nowSec < nbf` -> `NotYetValid`) are evaluated against the caller's explicit `nowSec: int` (RFC 7519 §4.1.4 / §4.1.5).

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode jwt_sign.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp AILANG_DEV_STDLIB=1 ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [PyJWT](https://github.com/jpadilla/pyjwt) 2.15.1 | general inspiration | Encoding and verifying tokens in general | José Padilla | [MIT](https://github.com/jpadilla/pyjwt/blob/2.15.1/LICENSE) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | answers checked against | HS256 and HS512 tokens | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |
| [Go standard library](https://go.dev/) | answers checked against | EdDSA key, signature and token | The Go Authors | [BSD-3-Clause](https://go.dev/LICENSE) |

Publications and standards:

- Jones, M., Bradley, J. & Sakimura, N. (2015). JSON Web Signature (JWS). RFC 7515, IETF. <https://www.rfc-editor.org/rfc/rfc7515> — Signing format; example A.1 in the tests.
- Jones, M., Bradley, J. & Sakimura, N. (2015). JSON Web Token (JWT). RFC 7519, IETF. <https://www.rfc-editor.org/rfc/rfc7519> — exp, nbf and iat claims.
- Jones, M. (2015). JSON Web Algorithms (JWA). RFC 7518, IETF. <https://www.rfc-editor.org/rfc/rfc7518> — Smallest HMAC key (3.2).
- Liusvaara, I. (2017). CFRG Elliptic Curve Diffie-Hellman (ECDH) and Signatures in JSON Object Signing and Encryption (JOSE). RFC 8037, IETF. <https://www.rfc-editor.org/rfc/rfc8037> — EdDSA; examples A.1 and A.4 in the tests.
- Josefsson, S. (2006). The Base16, Base32, and Base64 Data Encodings. RFC 4648, IETF. <https://www.rfc-editor.org/rfc/rfc4648> — base64url.

Expected values in the tests: published RFC examples, Python `hmac` and Go `crypto/ed25519`.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/jwt-sign) holds the same list for programs.
