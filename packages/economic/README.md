# sunholo/economic

Read invoices, customers and ledger entries from Visma e-conomic. API requests
need `Net`. The package also permits `IO` and `FS` for its smoke test.

For a project beside the `packages` directory, add this entry under
`[dependencies]` in `ailang.toml` and run `ailang lock`.

```toml
"sunholo/economic" = { path = "../packages/economic" }
```

Convert an amount to integer minor units without credentials or network access.
The result is `Ok(8750)`.

```ailang
module example

import pkg/sunholo/economic/money (toMinor)
import std/result (Result)

export pure func main() -> Result[int, string] = toMinor(87.5)
```

Use `api` to check the agreement with `requireAgreement` before reading
invoices. `client` handles requests, `filter` builds predicates and `page`
handles pagination. `decode` turns responses into records from `types`, and
`money` handles amounts and rates.

Save the example as `example.ail` and run `ailang run --entry main example.ail`.

Run `ailang test --package .` in the package directory for offline tests.
The smoke test also calls the public demo agreement. If the service returns
HTTP 403 with “Agreement was deregistered”, the live checks cannot complete.

See [AGENT.md](AGENT.md) for the full guide.
