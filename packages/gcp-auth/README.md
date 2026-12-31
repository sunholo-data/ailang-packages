# sunholo/gcp_auth

Resolve a Google Cloud project and obtain access tokens for API calls. The package effect ceiling is `FS`, `Net`, `Env`.

For an app beside this checkout’s `packages/` directory, add this dependency to `ailang.toml` and run `ailang lock`.

```toml
[dependencies]
"sunholo/gcp_auth" = { path = "../packages/gcp-auth" }
```

```ailang
import pkg/sunholo/gcp_auth/project (getDefaultProject)
import std/result (Ok, Err)

export func main() -> string ! {FS, Env} {
  match getDefaultProject() {
    Ok(id) => id,
    Err(_) => "No project configured"
  }
}
```

`project` checks `GOOGLE_CLOUD_PROJECT` first, then looks for local gcloud configuration or a quota project in Application Default Credentials. The example only needs `FS` and `Env`. Use `token.getAccessToken` for authentication.

See [AGENT.md](AGENT.md) for details.
