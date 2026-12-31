# sunholo/s3_sigv4

Sign AWS S3 HTTP requests and build presigned S3 URLs using AWS Signature
Version 4 (`AWS4-HMAC-SHA256`). This package is pure and requires no effects
(`[effects] max = []`).

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/s3_sigv4" = { path = "../ailang-packages/packages/s3-sigv4" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/option (None)
import std/string (length, startsWith)
import pkg/sunholo/s3_sigv4/sigv4 (emptyPayloadHash, signRequest)

test "sign an S3 GET request" {
  let creds = {
    accessKeyId: "AKIAIOSFODNN7EXAMPLE",
    secretAccessKey: "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
    sessionToken: None
  };
  let req = {
    method: "GET",
    host: "examplebucket.s3.amazonaws.com",
    path: "/test.txt",
    query: [],
    headers: [],
    payloadHash: emptyPayloadHash(),
    region: "us-east-1",
    service: "s3",
    amzDate: "20130524T000000Z"
  };
  let signed = signRequest(creds, req);
  startsWith(signed.authorization, "AWS4-HMAC-SHA256 Credential=AKIAIOSFODNN7EXAMPLE/20130524/us-east-1/s3/aws4_request") &&
  length(signed.signature) == 64
}
```

The `sigv4` module exports `signRequest`, `presignUrl`, `payloadHash`,
`emptyPayloadHash`, `unsignedPayload`, and lower-level canonicalization and key
derivation helpers (`uriEncode`, `canonicalRequest`, `deriveSigningKey`).

See [AGENT.md](AGENT.md) for the full guide.
