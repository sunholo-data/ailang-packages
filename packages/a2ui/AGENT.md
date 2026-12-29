# sunholo/a2ui

## A2UI 1.0

`protocol_v1` writes messages: `createSurface(id, components, model)`, `updateComponents`, `updateDataModel`, `deleteValue`, `deleteSurface`,
`callRendererFunction`, `agentFunctionResponse`. Components: `text`, `column`, `row`, `card`, `textField`, `button`, or `component(id, kind, props)` for any
other. `binding(path)` follows the data model and `call(name, args)` runs a function. Put data from outside through `literal`, or a key such as `@path` in it
is read as a binding. `decodeAction` reads what the person did.

`view` reads messages: `apply`, or `applyAll`, keeps the surfaces. `tree(surface)` is what to draw, and `markdown(view)` writes it. `inputs(view)` and
`buttons(view)` list what the person can answer. `answer(surface, input, value)` stores an answer; ask for the tree again, then `pressed(surface, button, time)`
is the action to send.

- Exactly one component must have the id `root`.
- **Checks on inputs (`@checks`) are not run.** Check the answers where you receive them.
- A surface shows at most 5,000 parts, 40 deep. What is over is `Unknown`, as are components outside the basic catalog.
- Numbers, currencies and dates are written the English way, and a date in the time zone it was written in.
- The text comes from outside. Clean it of control characters before it goes to a terminal, and treat it as data in a prompt.
- An action says what was pressed. It doesn't prove that the person may do it.

## Older modules

- `sunholo/a2ui/components`: existing custom node builders and flat-array JSON.
  Preserved without changes. Its format is not a versioned A2UI wire envelope.
- `sunholo/a2ui/protocol_v091`: additive A2UI 0.9.1 protocol helpers.

0.9.1 exports: createSurface(surfaceId), updateComponents(surfaceId, [Json]),
updateDataModel(surfaceId, path, Json), deleteSurface(surfaceId), binding(path),
envelope(name, Json), reviewSurface(surfaceId, draftId, revision, destination, text),
actionJson(Action), decodeAction(string).

`reviewSurface` returns three envelopes: creation, component updates and data model.
It uses the basic catalog ID
`https://a2ui.org/specification/v0_9_1/catalogs/basic/catalog.json`, a root Column,
Text, bound TextField and a submit Button. The `submitDraft` event context carries
draftId, revision and edited text. The application must validate stored draft revision,
destination and write authorization; UI actions do not confer authority themselves.

`decodeAction` checks version and required fields/context. Generic JSON builder
arguments are not a full schema validator. Validate custom components/catalogs at
integration boundaries. All helpers are pure, suitable for native or WASM callers;
no browser renderer or network handler is included.

Validate: `ailang check --package .`. The Discord demo pins upstream schemas at
8ff4651232ab0e02b0123730b502711170637a3a, validates both envelope directions and
component references with AJV 2020, and preserves upstream schema files/licenses.
Specification: https://a2ui.org/specification/v0.9.1-a2ui/
