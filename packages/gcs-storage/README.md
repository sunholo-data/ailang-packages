# sunholo/gcs_storage

Build and parse Cloud Storage object locations, download files and initiate resumable uploads. The package effect ceiling is `Net`, `FS`, `Env`, `Clock`.

For an app beside this checkout’s `packages/` directory, add this dependency to `ailang.toml` and run `ailang lock`.

```toml
[dependencies]
"sunholo/gcs_storage" = { path = "../packages/gcs-storage" }
```

```ailang
import pkg/sunholo/gcs_storage/uri (gcsUri, gcsBucket)

test "extract the bucket from a nested object path" {
  gcsBucket(gcsUri("reports", "2026/june.csv")) == "reports"
}
```

Use `uri.parseGcsUri` to handle malformed input explicitly. The shorter `gcsBucket` returns an empty string on failure. The `client` module provides `downloadToTemp` and `initResumableUpload`.
