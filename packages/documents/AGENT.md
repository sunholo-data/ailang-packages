# sunholo/documents

## Modules

- `sunholo/documents/tool`: `offered`, `answer`, `refusal`, for the file tools you have. Effects of `answer`: `FS`, `Process`.
- `sunholo/documents/read`: `read`, and the type `Reader`. Effects: `FS`, `Process`.
- `sunholo/documents/ocr`: the type `Ocr` (`Off`, `Small`, `Docling`), `ocrNamed` for a setting, `picture`. Effects: `FS`, `Process`.
- `sunholo/documents/kind`, `sunholo/documents/part`, `sunholo/documents/page` (pure): `kindOf`, `part`, `inLines`.

## Use

```ailang
import pkg/sunholo/documents/ocr (Small)
import pkg/sunholo/documents/tool as Documents (offered)

let tools = Documents.offered(schemas("text"))   -- the tool called `read` now says that it reads documents
let reader = { ocr: Small, keep: "${session}.documents" }

-- When the model calls a tool:
match action {
  Read(path, from, _) => match Documents.answer(reader, path, from) { Some(text) => text, None => ... read it as before ... },
  Write(path, _) => match Documents.refusal(path) { Some(why) => why, None => ... write it as before ... },
  ...
}
```

## Rules

- **Without `refusal`, a model can spoil a document** by writing text to it, or by editing what looked to it like text.
- **`keep` holds the text of what was read**, so that the next part of a long scan doesn't take minutes again. Give it a folder that only this user
  can read, or `""` to keep nothing. A file that changed is read again.
- **Programs it runs**, if you limit them: `sh`, `mktemp`, `rm`, `pdftotext`, `pdftohtml`, `pdftoppm`, `pdfinfo`, `pdfimages`. `uv` is started through `sh`.
- **Time:** allow a program 10 minutes, as `uv` may have to fetch things. At most 100 pages of a scan are read at once; the text says how to go on.
- **The kind is told by the end of the name.** `Report.PDF` is one, `report` is not.
- **A document is a stranger's words**, as a web page is.
