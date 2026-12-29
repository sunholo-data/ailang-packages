# Documents for AILANG agents

An agent's `read` tool gives it garbage for a PDF or a Word file. This gives it the text as Markdown, on your machine and without a model.
[AGENT.md](AGENT.md) has the interface. [`harness_starter`](../harness-starter), [`web_pages`](../web-pages) and
[Oh My AILANG](https://github.com/sunholo-data/ohmyailang) use it.

```sh
ailang install sunholo/documents
```

[`ailang_parse`](https://github.com/sunholo-data/ailang-parse) does the reading. This package chooses how, and fits it to the tools that a harness has.

| File | Needs |
|---|---|
| Word, Excel, PowerPoint, OpenDocument, RTF, e-books | nothing more |
| PDF | [poppler](https://poppler.freedesktop.org) |
| Scanned pages of a PDF, and pictures of text | [uv](https://docs.astral.sh/uv), and poppler for PDFs |

The first time it meets a scan, uv fetches a small OCR program and what that needs, always in the same versions. After that it works without a
network, at about a second for each page. That program gets none of your keys. `docling` can be used in its place. It
finds headings, but it is some GB to fetch, took about 12 seconds for one page here, and left out a table that it took for a picture. OCR makes
mistakes, and the model is told so.

Nothing is sent anywhere, and no model is asked.
