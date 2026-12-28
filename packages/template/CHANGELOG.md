# Changelog

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: written by hand; no other program was run.
- No behaviour change.

## 0.1.0

Initial release of `sunholo/template`:
- Value, AST, and error types (`sunholo/template/types`): `TplValue` (`TNull`, `TBool`, `TInt`, `TFloat`, `TStr`, `TList`, `TMap`), `TplError`, `TplFilter`, `TplNode`, `Template`, `formatError`, `isTruthy`, `valueToString`, `lookupPath`.
- Mustache/Jinja-subset parser (`sunholo/template/parser`): `parse` returning `Result[Template, TplError]` with 1-based line/column diagnostics for unclosed, mismatched, or invalid tags and filters.
- Safe renderer (`sunholo/template/render`): `escapeHtml`, `applyFilter`, `render`, `renderValue`, `renderString` with HTML-escaping by default (`{{var}}`), explicit raw output (`{{{var}}}`), dotted path lookup with lexical scope fallback, sections (`{{#items}}...{{/items}}`), inverted sections (`{{^items}}...{{/items}}`), conditionals (`{{#if cond}}...{{else}}...{{/if}}`), comments (`{{! ... }}`), and built-in filters (`upper`, `lower`, `trim`, `default("x")`, `escapeHtml`).
- Frozen oracle tests, XSS-escaping property tests, and pure `_smoke.ail`.
