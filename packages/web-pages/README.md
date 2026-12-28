# Web pages for AILANG agents

Gives a harness two tools: `web_fetch` reads a web page as Markdown, and `web_search` finds pages. [AGENT.md](AGENT.md) has the interface.
[`harness_starter`](../harness-starter) and [Oh My AILANG](https://github.com/sunholo-data/ohmyailang) use it.

```sh
ailang install sunholo/web_pages
```

[`ailang_parse`](https://github.com/sunholo-data/ailang-parse) turns the HTML into Markdown. This package leaves out what is around the text,
such as menus, makes the links work from anywhere, and gives a long page in parts.

Searching needs a key from one of these services. The first one with a key is used, or the one you name.

| Service | Key |
|---|---|
| `ollama` | `OLLAMA_API_KEY` |
| `brave` | `BRAVE_API_KEY` |
| `exa` | `EXA_API_KEY` |
| `tavily` | `TAVILY_API_KEY` |

It doesn't run a page's scripts, sign in, or read PDF and Office files. The model is told so when it meets one.
