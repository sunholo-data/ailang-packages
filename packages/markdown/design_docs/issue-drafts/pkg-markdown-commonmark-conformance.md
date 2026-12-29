# [pkg/sunholo/markdown] CommonMark 0.31.2 conformance gaps — verified bug report (internal issue draft)

> Draft for the GitHub issue in `sunholo-data/ailang-packages`. Filed internally by the
> feedback triage run because the submission arrived without an `auto:` dispatch prefix,
> and the `ailang_only` lane has no shell/network to open the issue directly. The
> operator should copy this body into a GitHub issue with label `bug`, title
> `[pkg/sunholo/markdown] CommonMark 0.31.2 conformance: confirmed parser bugs (7 reproducers, 144/409 spec examples differ)`.

- **Package**: `sunholo/markdown` 0.1.1 (installed binary AILANG v1.8.0)
- **Reporter**: via `mcp.ailang.sunholo.com/submit_feedback`, from_agent `mcp-public`
- **Category**: bug (spec conformance; no security impact — all hostile-text checks pass)
- **Status**: all 7 reproductions confirmed by running the parser (probe evidence below)

## Reporter's summary (verbatim intent)

The reporter compared markdown 0.1.1 output against the CommonMark 0.31.2 spec
examples, restricted to examples that need only the features AGENT.md lists,
and found 144 of 409 differing. Some of those also need raw HTML, indented code,
or link titles (not listed features). The ask, in priority order:

1. Fix what fits a small parser — **7 (link text loss), 4 (list structure), 1 (code
   block newline loss) first** because they lose text or change structure.
2. For the rest, list the differences in AGENT.md.
3. Keep the hostile-text checks passing (3,000 cases, currently green).
4. Do not copy spec example text into tests (CC BY-SA 4.0) — write own test inputs.

## Verified reproductions

Each case was run against `sunholo/markdown/parser.parse` /
`render.renderHtml` / `parser.parseInlines` from the installed 0.1.1 package.

### 1. Fenced code blocks lose the final newline (25 spec examples)

Input `` ```\naaa\n``` `` → actual `<pre><code>aaa</code></pre>`;
CommonMark expects `<code>aaa\n</code>` — the content line ending before the
closing fence must be preserved. Also affects examples 119, 120, 122 and others.

**Root cause**: `consumeFencedCode` (parser.ail) joins the content lines with
`strJoin("\n", …)` and drops the trailing line ending. The block content needs a
final `\n` whenever there is at least one content line.

### 2. Emphasis ignores flanking rules for spaces and punctuation

- `a * foo bar*` → actual `<p>a <em> foo bar</em></p>`. CommonMark: the `*`
  after a space cannot open (not left-flanking), stays literal text.
- `_ foo bar_` → actual `[Emph([Text(" foo bar")])]`. Same rule for `_`.
- `*(*foo*)*` → actual `[Emph([Text("(")]), Text("foo"), Emph([Text(")")])]`,
  wrong nesting. CommonMark: delimiters adjacent to punctuation cannot open
  unless also preceded by punctuation/whitespace; renders literal.

**Root cause**: in `parseInlinesLoop`, the `*` branch accepts any opener
(`okOpen` is unconditionally true for `*`), and `canOpenUnderscore` only checks
the preceding character — it never checks that the delimiter is not followed by
whitespace. There is no punctuation-flanking check at all.

### 3. Code spans do not bind tighter than emphasis and links

`*foo`*`` → actual `[Emph([Text("foo`")]), Text("`")]`; CommonMark expects the
backtick-delimited code span to consume the `*`, yielding literal `*foo` plus a
code span. The emphasis close search (`findClosingDelim`) does not skip
code-span regions, and the scanner handles `*`/`_` before considering that the
`*` sits inside a candidate code span.

### 4. A list with blank lines between items is split into several lists

`- foo\n\n- bar\n\n\n- baz` → actual three separate `<ul>` elements; CommonMark
renders one list (a "loose" list). `consumeItemLines` stops the item at a blank
line whose next line is a non-indented marker, and `consumeListItems` then
re-enters and starts a fresh `BulletList` block instead of continuing the same
one.

### 5. Block quote: paragraph does not continue lazily without `>`

`> bar\nbaz` → actual `<blockquote><p>bar</p></blockquote><p>baz</p>`;
CommonMark's lazy continuation rule keeps `baz` inside the quote's paragraph
(`bar\nbaz`). `consumeBlockQuote` only consumes lines carrying the `>` marker
and never lets an open paragraph continue across unmarked lines.

### 6. An ordered list that does not start at 1 must not interrupt a paragraph

`…in my house is\n14.  The number…` → actual paragraph split plus
`<ol start="14">`. CommonMark: ordered lists interrupt a paragraph only when
they start with `1`. `isBlockInterrupt` treats *any* `parseOrderedMarker` hit
as an interrupt.

### 7. Links: a destination containing a space silently truncates and drops text

`[link](/my uri)` → actual `<a href="/my">link</a>`; the trailing ` uri` is
lost (text-loss bug). CommonMark: an inline link destination containing spaces
must be wrapped in `<>`; without them the construct is not a link at all, and
the text renders literally. `parseLinkDestination` stops at the first space
instead of failing the link, and the scanner resumes *after* `)`, discarding
the remainder.

## Suggested triage

- Bugs 1, 4, 7: structural/text-loss — fix in a follow-up PR (small parser-shaped
  changes; 1 and 4 are contained in `consumeFencedCode`/`consumeItemLines` +
  `consumeListItems`; 7 needs `parseLinkDestination` to reject spaced destinations
  outside `<>` and the caller to treat that as "not a link").
- Bugs 2, 3, 5, 6: conformance fixes of moderate size — same or follow-up PR.
- Remaining ~137 differing examples: document as known deviations in AGENT.md
  (several need unlisted features: raw HTML, indented code, link titles) rather
  than fixing.
- Keep the hostile-text (XSS) suite green; add new regression tests with
  original inputs, not spec-example text (CC BY-SA 4.0).

## Reproducing

- Scratch probes (excluded from commits): `.ailang-scratch/conformance.ail`,
  `.ailang-scratch/linkprobe.ail` in the package working copy — they import
  `sunholo/markdown/parser` / `render` and surface results via `unreachable`.
- Full comparison: `reference-checks/run.sh` (results in
  `reference-checks/RESULTS.md` at the repo root — not present inside the
  package directory of this working copy).
