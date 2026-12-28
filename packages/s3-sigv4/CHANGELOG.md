# Changelog

## 0.1.0

- Initial Layer 1 pure leaf release (`[effects] max = []`, zero external package dependencies).
- `sunholo/s3_sigv4/sigv4`: pure AWS Signature Version 4 request signer using `std/crypto.sha256Hex` and `std/crypto.hmacSha256Bytes`.
- Exports `uriEncode`, `canonicalUri`, `canonicalQueryString`, `canonicalHeaders`, `canonicalRequest`, `dateStamp`, `credentialScope`, `stringToSign`, `deriveSigningKey`, `signString`, `signRequest`, `presignUrl`, `payloadHash`, `emptyPayloadHash`, and `unsignedPayload`.
- Includes frozen official AWS S3 SigV4 GET, Presigned GET, PUT, general query-ordering, UTF-8/space path, and session-token reference vectors.
