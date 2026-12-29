# Changelog

## 0.2.1

- With `documents` 0.2.0.

## 0.2.0

- `callWith` and `markdownWith` also read scanned PDFs, with the OCR you choose. `call` and `markdown` still don't.
- [`documents`](../documents) reads the files now, with `ailang_parse` 0.81.1.

## 0.1.1

- Uses `ailang_parse` 0.80.0, so it can be installed next to `mcp_servers` without an override for `a2ui`. Needs AILANG 1.7.0.

## 0.1.0

First release: `web_fetch` reads a page, a PDF or an Office file as Markdown, and `web_search` searches with Ollama, Brave, Exa or Tavily.
