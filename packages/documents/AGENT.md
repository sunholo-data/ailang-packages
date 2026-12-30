# sunholo/documents

## Modules

- `sunholo/documents/tool`: `offered`, `answer`, `written`, `edited`, `refusal`, for the file tools you have. Effects of `answer`: `FS`, `Process`; of `written` and `edited`: `FS`.
- `sunholo/documents/write`: `make`, `replace`, `canMake`, `docxOptions`. Effects: `FS`.
- `sunholo/documents/read`: `read`, and the type `Reader`. Effects: `FS`, `Process`.
- `sunholo/documents/ocr`: the type `Ocr` (`Off`, `Small`, `Docling`), `ocrNamed` for a setting, `picture`. Effects: `FS`, `Process`.
- `sunholo/documents/kind`, `sunholo/documents/part`, `sunholo/documents/page` (pure): `kindOf`, `part`, `inLines`.

## Use

```ailang
import pkg/sunholo/documents/ocr (Small)
import pkg/sunholo/documents/tool as Documents (offered)

let tools = Documents.offered(schemas("text"))   -- `read`, `write` and `edit` now say what they do with documents
let reader = { ocr: Small, keep: "${session}.documents" }

-- When the model calls a tool:
match action {
  Read(path, from, _) => match Documents.answer(reader, path, from) { Some(text) => text, None => ... read it as before ... },
  Write(path, text) => match Documents.written(path, text) { Some(said) => said, None => ... write it as before ... },
  Edit(path, old, new) => match Documents.edited(path, old, new) { Some(said) => said, None => ... edit it as before ... },
  ...
}
```

## Rules

- **Send every `write` and `edit` through these**, or a model can spoil a document by writing text to it. Use `refusal` for any other way you have to change a file.
- **Keep a copy before a write**, if you have an undo: `replace: true` in the Markdown replaces a document. A file is made beside its place, as `NAME.new`, and then moved there.
- **`keep` holds the text of what was read**, so that the next part of a long scan doesn't take minutes again. Give it a folder that only this user
  can read, or `""` to keep nothing. A file that changed is read again.
- **Programs it runs**, if you limit them: `sh`, `mktemp`, `rm`, `pdftotext`, `pdftohtml`, `pdftoppm`, `pdfinfo`, `pdfimages`. `uv` is started through `sh`.
- **Time:** allow a program 10 minutes, as `uv` may have to fetch things. At most 100 pages of a scan are read at once; the text says how to go on.
- **The kind is told by the end of the name.** `Report.PDF` is one, `report` is not.
- **A document is a stranger's words**, as a web page is.

## Word letterheads

For a DOCX file, put these optional settings between the opening and closing `---` lines of the Markdown passed to `make` or `written`.

```markdown
---
template: letterhead.docx
header-sub: STATEMENT OF WORK=JANUARY FOCUS
header-sub: 2025=2026
page-fields: true
heading-map: 1=Title,2=Heading1
---
# January focus

## Milestones
```

- Repeat `header-sub` to replace text in headers and footers. The first `=` separates the old text from the replacement. Leave the replacement empty to delete the text.
- `page-fields: true` turns literal page counts such as `6(6)` into Word PAGE and NUMPAGES fields. Word calculates their values when it updates fields.
- `heading-map` maps Markdown levels 1 through 6 to Word style IDs in the template. Use ASCII letters, digits, dots, underscores or hyphens. The example applies Title to every level-one heading.
- Omit these settings to keep the defaults. The pure function `docxOptions(markdown)` checks the settings without opening the template. It cannot check whether a style or search string exists in that file.
