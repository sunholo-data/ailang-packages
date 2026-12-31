# sunholo/firestore

Read, write and query Firestore documents through the REST API. The package effect ceiling is `Net`, `FS`, `Env`.

For an app beside this checkout’s `packages/` directory, add this dependency to `ailang.toml` and run `ailang lock`.

```toml
[dependencies]
"sunholo/firestore" = { path = "../packages/firestore" }
```

```ailang
import pkg/sunholo/firestore/fields (buildFields, intVal, asInt)

test "read a stored item count" {
  let fields = buildFields([{key: "items", value: intVal(12)}]);
  asInt(fields, "items") == 12
}
```

`fields` converts between AILANG values and Firestore field maps. Use `client` for document operations and `query` for filters, ordering and structured queries.

See [AGENT.md](AGENT.md) for details.
