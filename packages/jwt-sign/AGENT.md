# sunholo/jwt_sign — Agent Guide

Layer 1 pure JWT signing & strict verification (`[effects] max = []`, zero external package dependencies).

**Requires AILANG >=1.8.0 (Core-6 `std/crypto` + Core-5 `std/json.decodeStrict`)** — all functions are 100% pure (`! {}`) with explicit keys and `nowSec: int` timestamps (zero hidden `Clock` or `Rand` effects).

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

## Credits & Inspiration

JWT signing and verification APIs inspired by `PyJWT`, `python-jose`, and R `jose`, implementing RFC 7515 (JWS), RFC 7519 (JWT), RFC 8037 (EdDSA/Ed25519), and RFC 4648 §5 canonical unpadded base64url.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
