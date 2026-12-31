# Documents for AILANG agents

An agent's `read` tool gives it garbage for a PDF or a Word file, and its `write` can only make text. With this, `read` gives the text as Markdown,
`write` makes documents from Markdown, and `edit` changes words in a Word file, on your machine and without a model.
[AGENT.md](AGENT.md) has the interface. [`harness_starter`](../harness-starter), [`web_pages`](../web-pages) and
[Oh My AILANG](https://github.com/sunholo-data/ohmyailang) use it.

```sh
ailang install sunholo/documents
```

[`ailang_parse`](https://github.com/sunholo-data/ailang-parse) does the reading and writing. This package chooses how, and fits it to the tools that a harness has.

## Reading

| File | Needs |
|---|---|
| Word, Excel, PowerPoint, OpenDocument, RTF, e-books | nothing more |
| PDF | [poppler](https://poppler.freedesktop.org) |
| Scanned pages of a PDF, and pictures of text | [uv](https://docs.astral.sh/uv), and poppler for PDFs |

The first time it meets a scan, uv fetches a small OCR program and what that needs, always in the same versions. After that it works without a
network, at about a second for each page. That program gets none of your keys. `docling` can be used in its place. It
finds headings, but it is some GB to fetch, took about 12 seconds for one page here, and left out a table that it took for a picture. OCR makes
mistakes, and the model is told so.

## Writing

Markdown written to `report.docx` becomes a Word file. The same goes for `pptx`, `xlsx`, `odt`, `ods` and `odp`.

```markdown
---
title: Tea report
template: modern
---
# Tea report

![Prices](chart.png)
```

- **`template`** is one of the looks that come with this, `minimal`, `modern` or `classic` for Word and `paper`, `bold` or `midnight` for slides, or a
  file of your own (`docx`, `pptx` or `odt`), such as a letterhead. The first of each is used if you name none.
- **Word image widths** can use a percentage of the template column. Put `![Prices](chart.png){width=50%}` in its own paragraph. Use a whole number from 1 to 100. Omit the height to keep the aspect ratio.
- **A document that is there already is left alone**, unless the top says `replace: true`. It may have a layout and comments that the Markdown doesn't.
- **In slides, `---` starts the next one.**
- **In sheets, each table is one**, and columns of numbers and dates are stored as such. Formulas are stored as text.
- **PDFs can be read, but not made.**

An `edit` of a `docx` changes words that are in one paragraph and there once. Its layout, comments and all else stay as they are.

Nothing is sent anywhere, and no model is asked.
