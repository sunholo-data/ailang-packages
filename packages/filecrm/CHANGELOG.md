# Changelog — sunholo/filecrm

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
