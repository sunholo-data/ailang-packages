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

Operations: `add(parent, id, node)`, `set(id, props)`, `append(id, text)`, `focus(id)`, `del(id)`. Also `style(surface, css)` and
`picture(base64Png)`, which a node names by the picture's SHA-256.

## Hear what the person does

Needs `Reply` of `std/terminal`, which is in AILANG after 1.9.0. Inside `withTerminal`:

1. Print `hello("app", ["edit"])` and read events for up to a second. `events.read` turns each `Reply(t)` into an `Event`: `Hello(features)`
   first means Tern, `Attributes` first means another terminal. Keep the keys that arrive meanwhile.
2. Open with `listen` in place of `open`.
3. Keep at most two frames ahead of `Drawn(n)`, and put what comes up meanwhile into the next frame. **Read every reply**: a lost `Drawn`
   stops the drawing.
4. `Pressed`, `Changed`, `Focused` and `Edited` name the node. You own the text of an `editor` or `input`: apply `Edited` only if its `size` is
   `units(text)`, and send the new `text` and `cursor`. Offsets are UTF-16 units.
5. Print `close`, then read until nothing comes for 100 ms, still inside `withTerminal`. Anything left goes to the shell as typing.

A program for older AILANG uses `open`: Tern then sends nothing.

## Cards

`cards` draws an A2UI 1.0 card from `sunholo/a2ui` with Tern's own controls.

```ailang
draw("card1", view)                       -- the node
changed("card1", view, node, value)       -- Some((input, value)): give both to a2ui's answer(surface, input, value)
button("card1", view, node)               -- Some(button): give it to a2ui's pressed(surface, button, time)
field("card1", view, node)                -- Some(input): the text field that Focused or Edited names
redraw("parent", oldNode, newNode)        -- the operations from one drawing to the next
```

A card comes from a tool. Show the person what a button is about to send before a model that can run commands gets it. Pictures are
drawn as links, so a card can't make Tern fetch anything.

## Rules

- Number frames upwards from 1. An empty frame returns `""`, so don't count it.
- **Ask first.** Another terminal may show these messages as text, and Tern ignores them when the person has turned surfaces off. Honour
  `TERN_TSP=0`, and don't ask inside tmux, screen or zellij.
- Text can't end a message early: JSON writes control characters as escapes.
