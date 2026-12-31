# sunholo/a2ui

[A2UI](https://a2ui.org) lets an agent send a card or a form as data, which each app draws with its own parts. This package writes those messages
and reads them, in AILANG.

```ailang
import pkg/sunholo/a2ui/protocol_v1 (createSurface, card, column, textField, button, binding)

createSurface("signup", [card("root", "all"), column("all", ["name", "go"]), textField("name", "Name", "/name")]
  ++ button("go", "Join", "join", [kv("name", binding("/name"))]), [])
```

```ailang
import pkg/sunholo/a2ui/view (applyAll, tree, markdown, inputs, buttons)

match applyAll([], messages) { Ok([s]) => match tree(s) { Some(v) => markdown(v), None => "" }, _ => "" }
```

Try it: `ailang run --package-dir . --caps IO --entry main show.ail < messages.jsonl`

See [AGENT.md](AGENT.md) for the details.
