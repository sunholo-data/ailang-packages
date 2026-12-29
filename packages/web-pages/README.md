# Web pages for AILANG agents

Gives a harness two tools: `web_fetch` reads a web page, a PDF or an Office file as Markdown, and `web_search` finds pages. [AGENT.md](AGENT.md) has the interface.
[`harness_starter`](../harness-starter) and [Oh My AILANG](https://github.com/sunholo-data/ohmyailang) use it.

```sh
ailang install sunholo/web_pages
```

[`ailang_parse`](https://github.com/sunholo-data/ailang-parse) turns the HTML and the files into Markdown. This package leaves out what is around the text,
such as menus, makes the links work from anywhere, and gives a long page in parts.

Searching needs a key from one of these services. The first one with a key is used, or the one you name.

| Service | Key |
|---|---|
| `ollama` | `OLLAMA_API_KEY` |
| `brave` | `BRAVE_API_KEY` |
| `exa` | `EXA_API_KEY` |
| `tavily` | `TAVILY_API_KEY` |

PDFs need `pdftotext` and `pdftohtml`, from [poppler](https://poppler.freedesktop.org). Word, Excel, PowerPoint, OpenDocument, RTF and e-book
files need nothing more. Scanned PDFs need [uv](https://docs.astral.sh/uv), and a harness that turns that on. All are read on your machine, without a
model, by [`documents`](../documents).

It doesn't run a page's scripts or sign in. The model is told so when it meets such a page.
