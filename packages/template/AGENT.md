# sunholo/template

Pure Mustache/Jinja-subset safe template engine. Zero external package dependencies and zero effects (`[effects] max = []`).

## Modules

- `sunholo/template/types` — `TplValue` (`TNull`, `TBool`, `TInt`, `TFloat`, `TStr`, `TList`, `TMap`), `TplError`, `TplFilter`, `TplNode`, `Template`, `formatError`, `tplTypeName`, `isTruthy`, `valueToString`, `lookupPath`.
- `sunholo/template/parser` — `parse(src)` returning `Result[Template, TplError]` with 1-based line/col errors.
- `sunholo/template/render` — `escapeHtml`, `applyFilter`, `render`, `renderValue`, `renderString`.

## Syntax & Security

- `{{var}}` / `{{user.name}}` / `{{.}}`: HTML-escaped by default (`&`, `<`, `>`, `"`, `'`).
- `{{{var}}}`: explicit raw unescaped output.
- `{{! comment }}`: comment (ignored).
- `{{#items}}...{{/items}}`: section (iterates lists pushing each item onto the scope stack, pushes maps, renders once for truthy scalars, skips falsy/empty/missing).
- `{{^items}}...{{/items}}`: inverted section (renders once for missing/falsy/empty).
- `{{#if cond}}...{{else}}...{{/if}}`: conditional (`{{else}}` optional).
- Filters: `upper`, `lower`, `trim`, `default("x")` (also accepts `'x'`), `escapeHtml` (never double-escaped when used inside `{{...}}`).
- `default("...")` output is still HTML-escaped when rendered inside `{{...}}`.

## Validation

```bash
ailang check --package .
ailang check --strict-bytecode types.ail
ailang check --strict-bytecode parser.ail
ailang check --strict-bytecode render.ail
ailang test --package .
ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Mustache specification](https://github.com/mustache/spec) 1.4.3 | interface modelled on | {{x}}, {{{x}}}, {{#x}}, {{^x}}, {{! }} and scope lookup | Mustache Contributors | [MIT](https://github.com/mustache/spec/blob/v1.4.3/LICENSE) |
| [Handlebars](https://github.com/handlebars-lang/handlebars.js) | interface modelled on | `{{#if}} ... {{else}} ... {{/if}}` blocks | Yehuda Katz and contributors | [MIT](https://github.com/handlebars-lang/handlebars.js/blob/master/LICENSE) |
| [Jinja](https://github.com/pallets/jinja) 3.1.6 | interface modelled on | Pipe filters upper, lower, trim, default | Pallets | [BSD-3-Clause](https://github.com/pallets/jinja/blob/3.1.6/LICENSE.txt) |

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/template) holds the same list for programs.
