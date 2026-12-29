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

- For S3 only. The path is signed as it is, which is the S3 rule. Other AWS services remove `.`, `..` and double slashes from the path before signing, so a request to them with such a path is refused, whatever `service` says.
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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [AWS Signature Version 4 documentation](https://docs.aws.amazon.com/AmazonS3/latest/API/sig-v4-header-based-auth.html) | close to | name, encodeSlash flag and rule order of uriEncode | Amazon Web Services | [CC-BY-SA-4.0 (text), MIT-0 (code)](https://aws.amazon.com/terms/) |
| [AWS Signature Version 4 documentation](https://docs.aws.amazon.com/AmazonS3/latest/API/sig-v4-header-based-auth.html) | data from | Three worked examples with published signatures | Amazon Web Services | [CC-BY-SA-4.0 (text), MIT-0 (code)](https://aws.amazon.com/terms/) |
| [AWS Signature Version 4 Test Suite](https://github.com/boto/botocore/tree/1.45.8/tests/unit/auth/aws4_testsuite) | data from | Input of the get-vanilla-query-order-key-case case | Amazon.com, Inc. or its affiliates | [Apache-2.0](https://github.com/boto/botocore/blob/1.45.8/LICENSE.txt) |
| [AWS Signature Version 4 documentation](https://docs.aws.amazon.com/AmazonS3/latest/API/sig-v4-header-based-auth.html) | specification | The whole signing procedure | Amazon Web Services | [CC-BY-SA-4.0 (text), MIT-0 (code)](https://aws.amazon.com/terms/) |
| [botocore](https://github.com/boto/botocore) 1.45.8 | general inspiration | Signing steps in general; shared names are terms of the AWS specification | Amazon Web Services | [Apache-2.0](https://github.com/boto/botocore/blob/1.45.8/LICENSE.txt) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | answers checked against | A short signer the author wrote with the standard library | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Publications and standards:

- Berners-Lee, T., Fielding, R. & Masinter, L. (2005). Uniform Resource Identifier (URI): Generic Syntax. RFC 3986, IETF. <https://www.rfc-editor.org/rfc/rfc3986> — Percent-encoding and unreserved characters.

Expected values in the tests: the three worked examples in the Amazon S3 documentation, and a signer the writing agent wrote with Python's `hmac` and `hashlib`.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/s3-sigv4) holds the same list for programs.

## Third-party notices

### AWS Signature Version 4 Test Suite

`sigv4_test.ail` uses the input of the `get-vanilla-query-order-key-case` case. Copyright 2019 Amazon.com, Inc. or its affiliates. Licensed under the Apache License, Version 2.0 (https://www.apache.org/licenses/LICENSE-2.0). The expected values were computed separately.

### Amazon S3 documentation

`uriEncode` follows the `UriEncode` example in the documentation (sample code under MIT-0). `sigv4_test.ail` uses three of its worked examples.
