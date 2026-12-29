# Changelog

## 0.6.0

- `adapter` also compiles with the AILANG after 1.9.0, which has one more terminal event.
New, pure:

- `status`: tells the terminal whether the program works, waits for the person, or has finished or failed, with the Program Status Protocol (OSC 7501). Tern and Rex mark the tab with it and can notify you. Other terminals ignore it.

## 0.5.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on, with third-party notices.
- The statement "clean-room, zero copied code" is replaced by what the records show.

## 0.5.0

New, pure (`! {}`):

- `fmt`: reusable CLI formatting helpers for downstream packages without changing any existing widget or demo API:
  - `formatTable` / `formatTableWith` with `Align` (`Left`, `Center`, `Right`), `BorderStyle` (`Ascii`, `Rounded`, `Square`, `Plain`), `TableOptions` + `defaultTableOptions()`, Unicode column-width alignment, control sanitization, and optional `maxWidth` truncation.
  - `formatBox` / `formatBoxWith` with `BoxOptions` + `defaultBoxOptions()`, optional title, padding, min/max width wrapping, and sanitization.
  - `formatProgress` / `formatProgressWith` with `ProgressOptions` + `defaultProgressOptions()`, safe `total <= 0` handling, clamping, optional label, percent, and counts.
  - `alignCell` and `truncateCells` helpers.

## 0.4.1

Fixed: text of more than about 10,000 characters stopped the program ("max recursion depth") in `ui.safeText` and `ui.cells`, and so in
`rows.plain`, `rows.firstRows` and Markdown.

## 0.4.0

New, all pure:

- `markdown`: Markdown a line at a time, so a reply can be drawn while it is written. `settled` serves programs that can't
  keep state between pieces.
- `rows`: wrapping that keeps the spaces a line starts with, and `paint` for colours.
- `spans`: coloured text as data. `widgets.frameSpans` and `ui.screenRows` page through coloured rows. Escape codes in
  the text itself are still removed.
- `input_box`: a message box of several rows.
- `width`: columns per character, after Unicode 16.
- `events.lineEventWith`, `defaultLineKeys` and `without`, and `adapter.readInputWith`: a program can use `q`, `0`, `n` and `v` itself in line
  mode. The words `lineEvent` knows have not changed.

Changed: `ui.cells`, and so `wrap` and `pad`, now follow Unicode's widths. Braille, small shapes and most symbols count
as one column instead of two; accents that combine with the letter before them count as none.

Needs AILANG 1.0.0 or newer; 0.3.1 allowed older ones.

## 0.3.1

Fix: transcript integers. AILANG's `std/json` now decodes an integer literal such as `60` as `JInt(60)`; only fractional and
exponent literals stay `JNumber`. Older compilers give `JNumber(60.0)` for both.
`decodeTranscript` read integer fields only from `JNumber`, so on such a compiler every transcript,
including one `encodeTranscript` had just written, failed to decode. It now reads numbers with
`asNumber`. Fractional values are still refused, and nothing changes on older compilers.

## 0.3.0

Add a pure bounded Unicode codepoint text field: exact insertion, navigation,
backward/forward deletion, explicit submission and cancellation. Input limits
and control rejection preserve whole drafts; idle and resize never submit.

## 0.2.1

Fix staircase text and unintended scrolling in native raw terminal frames.
The IO adapter writes explicit CRLF between rows; an idempotent pure frameText
projection preserves ANSI/Unicode and leaves Line/Plain bytes unchanged.
The crew PTY harness now interprets visible cursor cells instead of relying only
on newline-split captures, catching the defect at actual terminal sizes.

## 0.2.0

Add reusable pure selection, confirmation and paging widgets with normalized events.
Add native/line/plain/auto IO adapters backed by `std/terminal` and exact line EOF
from `std/io.readLineOpt`; native acquisition errors are surfaced without changing
interaction mode. Preserve all existing `ui` APIs and sanitation behavior.

Add version-1 JSON transcripts with explicit viewport/style/bounds, complete event
round trips, UTF-8 byte limits and deterministic selection replay with ordered
frames. Persistence stays with the caller; capture is not automatic telemetry.

Upgrade `terminal-ui-demo` with immediate native keys, resizing, selection →
confirmation → paged reading, explicit mode/size flags and measured small-terminal
output. The binary needs IO and Env for arguments; the adapter library needs only IO.
Requires a supporting AILANG v0.54.0+ release; macOS/Linux native scopes only.

## 0.1.0

Experimental pure bounded terminal layout, sanitized cell wrapping, paging,
ANSI/plain frames and IO-only independent demo. Line-key input; no raw mode.
