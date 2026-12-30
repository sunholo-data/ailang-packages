# sunholo/motoko_ext_typefix_agent

This small Agent2Agent (A2A) example matches compiler diagnostics against
fixed patterns and suggests a correction without calling a model.
The package is pure (`[effects] max = []`).

Run these commands from a project next to the `ailang-packages` checkout.

```bash
ailang add --path ../ailang-packages/packages/motoko-ext-typefix-agent
ailang lock
```

```ailang
import pkg/sunholo/motoko_ext_typefix_agent/main (handle_typefix)

export pure func main() -> string {
  handle_typefix("IMP010: stringify is not exported by std/json")
}
```

The single export `handle_typefix` returns a JSON string with `suggestion`,
`confidence` and `related_design_doc`. Here it suggests `encode` with
confidence 0.85. Unrecognized errors get general debugging advice.
