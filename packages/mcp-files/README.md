# sunholo/mcp_files

Move user files into an `ailang serve-api` MCP service with code rather than
model output: single-use digest-stored upload tokens, SEP-2631 upload
descriptors, owner-bound `mcp-file://` references, ChatGPT `openai/fileParams`
fetches, and an inline MCP Apps upload widget. Pure logic lives in `core`,
`widget`, and `brand`; `flow` requires storage, network, and crypto effects
(`[effects] max = ["Net", "Clock", "Rand", "IO", "FS", "Env", "Declassify", "SharedMem"]`).

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/mcp_files" = { path = "../ailang-packages/packages/mcp-files" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/option (Some)
import pkg/sunholo/mcp_files/core (Accept, fileUri, parseFileRef, uploadVerdict)
import pkg/sunholo/mcp_files/widget (callAfterUpload, onUploadedProblem)

test "admit a valid upload, round-trip a fileRef, and check an auto-call template" {
  let id = "0123456789abcdef0123456789abcdef";
  let uri = fileUri("docparse", id);
  let auto = callAfterUpload("mcpParse", "{\"fileRef\":\"{{fileRef}}\"}");
  uploadVerdict(true, 100, 700, 512, 1024) == Accept &&
  parseFileRef("docparse", uri) == Some(id) &&
  onUploadedProblem(auto) == ""
}
```

Use `core` for Z3-verified upload/ref admission rules and SEP-2631 codecs,
`flow` (`createUpload`, `createUploads`, `acceptUploadFile`, `receiveViaHost`,
`resolveFileRef`, `releaseFileRef`, `fetchFileParam`) with your storage `Hooks`,
and `widget`/`brand` (`defaultWidgetConfig`, `uploadWidgetHtml`, `brandWith`)
for the upload UI.

See [AGENT.md](AGENT.md) for the full guide.
