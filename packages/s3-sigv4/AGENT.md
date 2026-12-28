# sunholo/s3_sigv4 — Agent Guide

Layer 1 pure AWS Signature Version 4 (SigV4) request signer (`[effects] max = []`, zero external package dependencies).

Uses `std/crypto.sha256Hex`, `std/crypto.hmacSha256Bytes`, and `std/bytes` (`fromString`, `toInts`, `toHex`).

## Import Paths

```ailang
import pkg/sunholo/s3_sigv4/sigv4 (
  Header, Credentials, SigV4Request, SignedRequest, PresignedUrl,
  payloadHash, emptyPayloadHash, unsignedPayload,
  uriEncode, canonicalUri, canonicalQueryString, canonicalHeaders, canonicalRequest,
  dateStamp, credentialScope, stringToSign, deriveSigningKey, signString,
  signRequest, presignUrl
)
```

## Key Types

- `Header = { name: string, value: string }`
- `Credentials = { accessKeyId: string, secretAccessKey: string, sessionToken: Option[string] }`
- `SigV4Request = { method: string, host: string, path: string, query: [Header], headers: [Header], payloadHash: string, region: string, service: string, amzDate: string }`
- `SignedRequest = { canonicalRequest: string, canonicalRequestHash: string, stringToSign: string, credentialScope: string, signedHeaders: string, signature: string, authorization: string, amzDate: string, payloadHash: string }`
- `PresignedUrl = { url: string, canonicalRequest: string, stringToSign: string, signature: string, expiresSeconds: int }`

## Notes

- `signRequest` automatically adds `host`, `x-amz-date`, `x-amz-content-sha256`, and (when `sessionToken` is `Some(tok)`) `x-amz-security-token` if not already present (case-insensitive).
- `presignUrl` adds `X-Amz-Algorithm`, `X-Amz-Credential`, `X-Amz-Date`, `X-Amz-Expires`, `X-Amz-SignedHeaders`, and optional `X-Amz-Security-Token`, signs with `UNSIGNED-PAYLOAD` (or `req.payloadHash` if non-empty), and appends `X-Amz-Signature`.
- `deriveSigningKey` chains raw 32-byte HMAC-SHA256 digests (`hmacSha256Bytes(message, key)`) — never hex intermediates — matching AWS SigV4.
- `uriEncode` operates on UTF-8 bytes (`std/bytes.toInts`) with uppercase `%XX` hex digits per RFC 3986.

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode sigv4.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --strict .
```

## Credits & Inspiration

API inspired by Python `botocore.auth` and `minio` signing helpers, implementing the AWS Signature Version 4 (SigV4) specification and RFC 3986 UTF-8 URI encoding.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
