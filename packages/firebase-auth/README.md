# sunholo/firebase_auth

Verify Firebase ID tokens locally via RS256 JWT validation against Google's
public X.509 certificates or via the Firebase Identity Toolkit REST API.
Effects ceiling: `[effects] max = ["Net", "Env"]` (`verifyFirebaseJWT` is pure
when given pre-fetched keys; `fetchFirebasePublicKeys` and
`verifyFirebaseJWTFull` require `Net`; `verifyIdToken` requires `Net` and
`Env`).

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/firebase_auth" = { path = "../ailang-packages/packages/firebase-auth" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/json (jo)
import std/result (Err)
import pkg/sunholo/firebase_auth/firebase_jwt (verifyFirebaseJWT)

test "reject an unsigned token when no matching public key is present" {
  match verifyFirebaseJWT("not.a.jwt", "my-firebase-project", jo([])) {
    Err(_) => true,
    _ => false
  }
}
```

Use `firebase_jwt` (`fetchFirebasePublicKeys`, `verifyFirebaseJWT`,
`verifyFirebaseJWTFull`) for local RSA verification without a web API key, or
`firebase_token` (`verifyIdToken`, `FirebaseUser`) to verify against the REST
API using `FIREBASE_WEB_API_KEY`.
