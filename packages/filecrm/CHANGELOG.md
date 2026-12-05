# Changelog — sunholo/filecrm

## 0.2.0

- Live Google Sheet sync in place: `sync --grid g.json --patch p.json` reads Sheets API values
  and writes single-cell updates and appended rows (formula columns named), never deletions.
- `confirm`: the new merge base stays pending until the patch is applied; a sync refuses to run
  over an unconfirmed one.
- `--adopt` for the first sync of an existing sheet.
- Breaking: `table.cellFor` takes the view (labels need the field path); `cli` import/sync rework.
- `labels:` in `crm.yaml`: stored values shown in the sheet's own vocabulary, both ways.
- Edits to read-only columns are reported in notes.

## 0.1.0

- Initial release: records as markdown + YAML front matter, configured by `crm.yaml`
  (field rules incl. per-item rules, weighted scores, stage order and gates, sort, list
  columns, spreadsheet views per record or per list item).
- CLI: `check`, `list`, `export` (markdown, `.xlsx` with one named tab per view, merge base
  snapshot),
  `import` (three-way cell merge, dry run by default, conflicts block and exit 1), `sync`,
  `touch`.
- `.xlsx` read and written through `sunholo/ailang_parse` (document types, xlsx generator and
  parser, 0.64.0+: typed number and date cells, clickable links); no external program,
  no Process effect.
- Z3-proved rules: range, score bounds, stage gate, merge decision, exit code.
