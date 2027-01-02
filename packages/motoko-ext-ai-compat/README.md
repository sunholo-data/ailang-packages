# sunholo/motoko_ext_ai_compat

Keep Motoko’s streaming result format when calling `std/ai.stepWithStream`. The
package effect ceiling is `AI`, `IO`, `Process`, `FS`, `Env`, `Net`, `SharedMem`,
`Clock`, `Stream`.

This example uses AILANG v0.40.2. The package’s `Message` record is
incompatible with v1.10.0.

With `ailang-packages` checked out beside your project, add this dependency
to your `ailang.toml`.

```toml
[dependencies]
"sunholo/motoko_ext_ai_compat" = { path = "../ailang-packages/packages/motoko-ext-ai-compat" }
```

Save this as `example_test.ail`, replacing `demo/app` with your package name.
Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import pkg/sunholo/motoko_ext_ai_compat/ai_compat (callStreamResult, AIStreamResult)

func ask(model: string) -> string ! {AI, IO} {
  let r = callStreamResult("What is 2 + 2?", 1, "demo", model);
  if r.ok then r.output else r.error_message
}

test "recognize a retryable provider error" {
  let r: AIStreamResult = {
    ok: false, output: "", chunks: [], streamed: true,
    error_message: "busy", provider: "motoko-or", status_code: 429,
    retryable: true, error_code: "RateLimit"
  };
  not r.ok && r.retryable && r.status_code == 429
}
```

`ai_compat.callStreamResult` takes the input, step number, stream ID and model. It
emits JSONL events as chunks arrive and returns the joined text in `output`. The
compatibility field `chunks` stays empty. Only `ask` needs a configured provider.
