# sunholo/tern_surface

Draws native components (Markdown, tool cards, diffs, editors, meters) in the [Tern](https://stencil.so/tern)
terminal. Pure: every function returns a string to print, or an operation to put in a frame. `tern docs protocol/index`
lists the components and their properties.

## Use

```ailang
import pkg/sunholo/tern_surface/surface (open, frame, node, add, append, close)

print(open("app", "My app"))
print(frame("app", 1, [add("app", "main", node("main", "col", [], [node("t", "md", [kv("text", js("# Hi"))], [])]))]))
print(frame("app", 2, [append("t", " there")]))
print(close("app"))
```

Operations: `add(parent, id, node)`, `set(id, props)`, `append(id, text)`, `focus(id)`. Also `style(surface, css)` and
`picture(base64Png)`, which a node names by the picture's SHA-256.

## Rules

- Number frames upwards from 1. An empty frame returns `""`.
- **One-way.** AILANG can't read a terminal's answers yet (sunholo-data/ailang#2983), so surfaces open with
  `listen: false`: keys still arrive through `std/terminal`, but clicks in the surface don't reach the program.
- **Ask first.** Another terminal may show these messages as text, and Tern ignores them when the person has turned
  surfaces off. Ask before the program starts, as
  [`bin/oma`](https://github.com/sunholo-data/ohmyailang/blob/main/bin/oma) does, and honour `TERN_TSP=0`.
- Text can't end a message early: JSON writes control characters as escapes.
