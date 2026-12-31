# Changelog

## 0.4.0

A2UI 1.0, next to the older modules, which are unchanged.

- `protocol_v1` writes every 1.0 message, including a whole surface in one message and both kinds of function call, and reads the actions that come back.
- `view` reads 1.0 messages from any agent or tool. It keeps the surfaces, follows bindings, templates and the basic catalog's formatting functions,
  and gives a tree to draw, the inputs and buttons in it, or Markdown.
- `show.ail` prints messages from stdin as Markdown.
- Needs AILANG 1.7.0.

Every message it writes is valid against the official 1.0 schema, and all 43 official examples of the basic catalog can be read.
