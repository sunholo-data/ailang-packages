# sunholo/gemini_files

Upload a file once and reuse its URI in Gemini requests through Vertex AI or Google AI Studio. The package effect ceiling is `Net`, `FS`, `Env`, `Clock`.

For an app beside this checkout’s `packages/` directory, add this dependency to `ailang.toml` and run `ailang lock`.

```toml
[dependencies]
"sunholo/gemini_files" = { path = "../packages/gemini-files" }
```

```ailang
import pkg/sunholo/gemini_files/endpoints (gcsUri)

test "reference a PDF in Cloud Storage" {
  gcsUri("research", "papers/tides.pdf") == "gs://research/papers/tides.pdf"
}
```

`endpoints` constructs Cloud Storage and AI Studio URLs. `upload.uploadFile` accepts base64 data, a MIME type and a display name. Keep the returned file record for `deleteFile`.

See [AGENT.md](AGENT.md) for details.
