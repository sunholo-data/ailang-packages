# Changelog

## 0.1.2

- `AGENT.md` says that only the S3 path rule is implemented. No behaviour change.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on, with third-party notices.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: the three worked examples in the Amazon S3 documentation, and a signer the writing agent wrote with Python's `hmac` and `hashlib`.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

- Initial Layer 1 pure leaf release (`[effects] max = []`, zero external package dependencies).
- `sunholo/s3_sigv4/sigv4`: pure AWS Signature Version 4 request signer using `std/crypto.sha256Hex` and `std/crypto.hmacSha256Bytes`.
- Exports `uriEncode`, `canonicalUri`, `canonicalQueryString`, `canonicalHeaders`, `canonicalRequest`, `dateStamp`, `credentialScope`, `stringToSign`, `deriveSigningKey`, `signString`, `signRequest`, `presignUrl`, `payloadHash`, `emptyPayloadHash`, and `unsignedPayload`.
- Includes frozen official AWS S3 SigV4 GET, Presigned GET, PUT, general query-ordering, UTF-8/space path, and session-token reference vectors.
