# sunholo/web_pages

```ailang
import pkg/sunholo/web_pages/web as Web (call, keyNames, open, tools)

-- Once:                 Web.open("")  gives Ok(Some(search)), Ok(None) if no key is set, or Err(why). "exa" names a service, "off" turns searching off.
-- Offer the tools:      Web.tools(search)
-- When the model calls: match Web.call(search, name, arguments) { Some(text) => text, None => ... not one of these tools ... }
```

- **Run with** the capabilities `Net`, `Env`, `FS` and `Process`, `--net-allow-http` for pages without encryption, and `--net-allow-localhost` to read a server on
  the same machine. AILANG refuses other private addresses by itself. `--net-timeout` limits how long a page may take; this asks for 30 seconds.
- **Files:** if you limit the programs that may run, allow `mktemp`, `pdftotext`, `pdftohtml`, `pdftoppm`, `pdfinfo` and `pdfimages`. A file lies in a
  folder of its own while it is read. AILANG stops at 5 MB; `AILANG_NET_MAX_BYTES=50MB` allows more.
- **Scanned PDFs:** `Web.callWith(Small, search, name, arguments)` reads them too, with `Small` or `Docling` from `sunholo/documents/ocr`. That needs `uv`
  and the program `sh`; its first use fetches the OCR program.
- **A page is a stranger's words.** Every result says so in its first line. That is a hint to the model and not a fence: a page can still
  try to talk it into something, so think about what else your harness lets it do.
- **Hide the keys** in `Web.keyNames()` from the commands your harness runs. `Search` holds the key, so don't print it.
- **Long pages** come in parts of up to 16,000 characters, whole lines each. A tool result that your harness cuts shorter loses the hint to go on.
  Each part fetches the page again.
- **`WEB_SEARCH_URL`** sends the searches to another address, for tests or a proxy. A key is still needed.
- **After a redirect to another site**, links without a host in them are resolved against the address that was asked for: AILANG doesn't
  say where a request ended up.

`sunholo/web_pages/page` is pure and works alone: `readable(html, url)` gives the title and the Markdown, `part` cuts it up, and `resolve` completes a link.
`sunholo/web_pages/file` has `markdown(kind, bytes)` for a file you already have in memory. For one on the disk, use [`sunholo/documents`](../documents).
`sunholo/web_pages/search` is pure too: what each service is asked, and what its answer means.
