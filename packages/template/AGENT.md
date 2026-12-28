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

## Credits & Inspiration

Template syntax and auto-escaping conventions inspired by `Mustache`, `Jinja2`, and R `glue`/`whisker`.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
