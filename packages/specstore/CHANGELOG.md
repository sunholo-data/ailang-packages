# Changelog

## 0.5.2

`specstore guide` prints a "What the requirements hold" section (the project context and each
requirement) when the standard defines `fields.context` and `fields.requirement`; a standard without
them renders exactly as before. Guide only: `check` does not read requirements yet. From PR #211, which
was never released; without it, regenerating a standard that has a requirements part drops that section.

## 0.5.1

Fix: the `specstore` launcher did not start on AILANG v1.0.0. Its `[bin]` caps were `IO,FS,Env`, but
`main` declares `Declassify` as well (the audit's information-flow checks), and v1.0.0 refuses an entry
point granted less than it declares (`E_CAPS_MISSING`). The caps are now `IO,FS,Env,Declassify`, the
package's own `[effects] max`. 0.5.0's code is unchanged.

## 0.5.0

Expected values: a `{{variable}}` parameter can now be held to the value it must carry on a given page,
not only to being present, of the right type and one of its allowed values. A wrong-but-valid value (a
discount of 10 where the promotion is worth 20; another model's name on a model page) used to pass.

Two ways, both written in the tagging plan, both opt-in. A plan that uses neither is judged exactly as
before.

- **On the visit**, `expect`, for the result of the visit's own test inputs, by event and parameter key:

      - {id: V03, url: /promo, consent: accept, expects: [E07], expect: {E07: {promo.discount: 20}}}

- **On the parameter**, `from_url`: an RE2 pattern whose first group, matched on the URL of the page that
  pushed, is the value. Written once per parameter, not once per page. `ignore_case: true` where only the
  case may differ. A page the pattern does not match is not judged on it.

      - {key: model.name, value: "{{modelName}}", from_url: "/models/([^/?#]+)", ignore_case: true}

The visit's expectation wins over `from_url`. Numbers compare as numbers (20.0 is 20). An array key
(`items[].name`) holds every element to the value. A mismatch is a failure, like a missing event; its line
says where the expectation came from, naming only the path of the URL, never the query string:

    service.name is "Consulting"; from the URL /services/analytics it should be "analytics"
    cta.location is "footer"; the visit expects "header"

A parameter checked against an expectation reads "as the spec says" in the round, not "present".

`specstore check` gains the check key `expected-values` (switch it on with a rule in the standard; the
template carries one, proposed): `expect` names events the visit expects and their `{{variable}}`
parameters, not fixed ones or unknown keys; `from_url` is on a `{{variable}}`, compiles, and has a group.

How: `seenOf` keeps each push's page URL on the push under a reserved key (`__specstore_page`), so the
judging functions see it without a new argument. `oneParam`, `paramProblems`, `paramsMatched`,
`paramResults` and `inVisitWith` take the visit's expectations for the event (`expectOf`); `bestPush` keeps
its signature (no expectations) beside `bestPushFor`.

Toolchain: AILANG v1.0.0. The `sunholo/ailang_parse` dependency moves from 0.59.0 to 0.73.0, since 0.59.0
uses `nth_or`, renamed `nthOr` in v1.0.0, so 0.4.1's CLI no longer loads on a current compiler. Tests:
`expect_test.ail` (16, new), `check_test.ail` (23), `qa_test.ail` (49), `view_test.ail` (13),
`deliver_test.ail` (10): 111 passed on v1.0.0.

## 0.4.1

Fix: the implementation guide's tables were unreadable in Apple Pages (every column one character
wide). 0.4.0 wrote the Word file with its own minimal writer, whose tables had no column grid and
"auto" cell widths: Word works widths out, Pages takes them literally. The `.docx` is now made by
AILANG Parse: `deliver` writes the guide as Markdown, as before, and hands that Markdown to
`sunholo/ailang_parse` (`services/markdown_parser.parseMarkdown`, `services/docx_generator.generateDocx`).
Both are file-only, so specstore's effects are unchanged (IO, FS, Env, Declassify). The `docx` module
now holds only the blocks and their Markdown; the hand-written WordprocessingML is gone. New
dependency: `sunholo/ailang_parse` 0.59.0. Checked by rendering the demo guide in LibreOffice and
macOS Quick Look: columns, borders, headings and code all as intended. Tests unchanged: 95 passed.

## 0.4.0

`specstore deliver`: what a developer gets before the site exists, from `spec.yaml` alone. No QA
round, no visit, no live site, no Cloud Run job.

    specstore deliver <standard.yaml> <spec-folder> <out-folder> [events=E01-E04 | events=E01,E03 | scope=<scope>] [date=YYYY-MM-DD]

Writes `<client> - v<version> - Implementation guide.docx` (and the same as `.md`) and
`<client> - v<version> - Tracking sheet.xlsx`. The shapes follow Flying Fish's output rules from their
specification prototype (Golden Palace, "Full implementation package" part 1 and "Tracking sheet"):
the guide has the change history, the GTM container and both snippets, project references, a
dataLayer overview with two complete push examples built from the spec (dot notation nested, `[]` as
a list of one object), and testing and support; the sheet has Events (one column per key), Parameters
(one row each, with its ID) and the Variable dictionary, filtered to the variables the selection uses.

A spec gains a `delivery` block (agency, contact name/role/email, `gtm_container`, `urls` dev/uat/prod,
`sheet_link`, `testing`) and events gain an optional `comment` for developers. Nothing is written until
the contact and a `GTM-` container are filled in: the rules say no placeholders. Only client-facing
fields are used: an event's `comment` (never its `note`), history rows marked "Sent to client", and
the delivery block; deviations and QA never appear, and a test fails if they do.

New modules `docx` (a minimal Word writer: title, headings, paragraphs, bullets, shaded code, tables;
the same blocks render as Markdown) and `deliver`. Tests: `deliver_test.ail` (10), `check_test.ail`
(23), `qa_test.ail` (49), `view_test.ail` (13); `rules.ail` 9 of 9 verified.

## 0.3.11

Parameter IDs that name their event. A standard that sets `patterns.param_id` and names the
`param-ids` check in a rule gets three checks on every parameter: it has an ID, the ID has the
standard's shape, and its event part is the event's own number (P0003.002 is parameter 2 of E03,
so a parameter moved to another event shows as a wrong ID). A parameter ID used twice in the spec is
reported. The event-and-parameter rule is proved in `rules.paramIdFits`. A standard without
`param_id` asks for nothing, so existing standards are unaffected. The sheet shows the ID: a
"Parameter ID" column on Parameters, and each parameter line on the Spec tab starts with it. The
event ID message reads "two to four digits", following Flying Fish's standard (E1001 for plans past
a thousand events); the pattern itself stays the standard's. Tests: `check_test.ail` (23),
`qa_test.ail` (49), `view_test.ail` (13); `rules.ail` 9 of 9 verified.

## 0.3.10

One push per verdict. When a page pushed an event more than once, a visit passed if any push matched
the spec, but the counts, the comment and every parameter's status came from the first push, so the
sheet could list gaps the verdict had not counted. All of them now come from the same push: the first
that matches in full, else the one closest to the spec (`bestPush`). Verdicts do not change; counts and
statuses now agree with them. On a real round of 17 November, two parameters listed as gaps (one
missing, one empty) were present on a second push. Tests: `qa_test.ail` (49), `check_test.ail` (16),
`view_test.ail` (13).

## 0.3.9

0.3.8 merged with the number fix made on `main` while 0.3.2–0.3.8 were in review (`f9d7359`, `54ecdaf`). Its entry was headed 0.3.2, which the registry already held for a different release, so it is recorded here:

Fix: numbers in specs and pushes. AILANG's `std/json` now decodes an integer literal such as `60` as `JInt(60)`; only fractional and
exponent literals stay `JNumber`. Older compilers give `JNumber(60.0)` for both.
`model.str` rendered a number by stripping `JNumber(` from `show`, so an integer spec field such as
`version: 2` read as `JInt(2` on such a compiler; `qa.valueText` matched only `JNumber`. Both now read
numbers with `asNumber` and give exactly the 0.3.1 text on every compiler (`2.0`, and `60` for a pushed
value). Signatures are unchanged.

0.3.8 read a whole-number spec field as `2`; 0.3.9 keeps the earlier `2.0`, as above. Timestamps keep 0.3.8's fix. Tests: `qa_test.ail` (47), `check_test.ail` (16), `view_test.ail` (13).

## 0.3.8

A skipped step is not a gap. The tag-check engine can mark a step optional (a pick that finds nothing on
the page is skipped and written in the visit's `steps_done`). An event the visit expects but never saw,
on a visit that skipped a step, now reads `could not check`, with the skipped step in its comment, not
`not pushed`: the visit may have stopped short of it. It gives no parameters and no counts, so totals
are not pulled down. An event the visit did see is judged as before; visits that forbid an event are
unchanged. The Read me says so.

Whole numbers in JSON read as numbers again. Since AILANG 0.60 `std/json` decodes a whole number as
`JInt`; the engine's millisecond timestamps are whole numbers, so every page read as time 0 and a visit's
pages came out in the order recorded, not the order visited. Timestamps, values and fields now accept
both. Test helpers given an empty-list arm the stricter compiler requires.
Tests: `qa_test.ail` (45), `check_test.ail` (16), `view_test.ail` (13).

## 0.3.7

Where each visit went. A round records, for each visit, the pages it went through in time order (paths
only: no host, no query string, no fragment, since a query can carry a search term or, after a login,
personal data). The Visits tab shows where a visit starts (from the spec) and the pages it reached in
the latest run: "4: / → /search → … → /stay/…". Tests: `qa_test.ail` (41), `view_test.ail` (13).

## 0.3.6

Every line describes itself, in every export. Each visit in a round carries its own comment, and the
sheet's Summary shows it on that visit's line: a consent-reject visit reads "correctly absent", not the
whole event's comment with every other visit in it. The event's full comment stays in the round and on
the Spec tab. A variable the dictionary types as `number` is compared as a number (3.00 is 3); a value
that is not a number is a gap of its own; text is still compared exactly. Observed values are not
written beside every parameter, since a logged-in visit can push personal data; a value appears only
where it differs from a fixed or allowed one. The sheet opens on a Read me tab: what each tab
shows and when to read it, and what every written value in Automatic check, Status and Result means
(a test keeps it complete). A Visits tab says what each visit does: the page, the consent choice, its
steps in words (or its `description`, when the spec gives one), and the events it expects and forbids.
Rounds from earlier versions load as before. Tests: `qa_test.ail` (38), `view_test.ail` (12).

## 0.3.5

A line says only what was checked. A `{{variable}}` whose dictionary entry lists allowed values is now
checked against them: a value outside the list is a gap, `not an allowed value`. A parameter without
a gap is `as the spec says` when its value was confirmed (a fixed value, or an allowed one) and
`present` when the dictionary gives no allowed values, so only "set" can be confirmed. The sheet's
Parameters tab writes the expected value out: the fixed value, `one of: …`, or `any value (name)`.
Each parameter carries its variable and allowed values from the spec's dictionary when the spec loads.
Tests: `qa_test.ail` (35), `view_test.ail` (9).

## 0.3.4

What went right shows as well as what went wrong, so a reader can trust the check. Each round
result now lists every visit that expects or forbids the event, with its own written verdict
(matched, gaps found, could not check, did not run; correctly absent, sent although forbidden),
and on the visit that checked them every parameter with a written status (as the spec says,
missing, empty, differs, not pushed). The round is written as block YAML. The Summary tab has a
line per event and visit, so a consent-reject visit that found nothing is a line of its own, and
counts every visit in its totals; a new Parameters tab lists every parameter with what the spec
expects and its status. The event's result sits on its first line only. Tests: `qa_test.ail` (31),
`view_test.ail` (8).

## 0.3.3

Output a person can read at a glance, in written values only: a result is never carried by colour.
`compare` writes, beside each event's state, a `check` (matched, gaps found, could not check,
waiting for release, no visit) and the parameter counts (`matched` of `expected`), and leads each
comment with them: "V01: 93 of 101 parameters match; …". The state still says "not tested" for a
match, since only a person sets a pass; the check says what the run found. `view` opens on a new
Summary tab (one written line per event, then the totals and what they were built from) and adds
Automatic check and Parameters columns to Spec and QA rounds; the Spec tab now shows a match,
which it hid before. Rounds written by earlier versions load as before, with those fields blank.
Tests: `qa_test.ail` (28), `view_test.ail` (5).

## 0.3.2

Two ways a spec could pass `check` and then fail every run. A `{{…}}` the standard's variable
pattern does not accept (`{{page_type}}` against camelCase) was compared as literal text, so each
such parameter failed on every page; `check` now refuses it under `notation`. A key through
`ecommerce.items` without `[]` (`ecommerce.items.item_id`) asked the list itself for the field and
always reported it missing; `check` now refuses it under a new check key, `arrays`, kept apart from
`key-casing` so a casing deviation does not waive it. The template standard gains an `arrays`
rule; an existing standard enables it by adding `check: arrays` to its rule on parameters. Found on
the first scheduled round against a real site. Tests: `check_test.ail` (16).

## 0.3.1

Builds on the AILANG compiler that ships #1443 (sunholo-data/ailang#2184): a `pure func` must
have an empty effect row. Ten declassifiers in `audit` were declared `pure ... ! {Declassify}`,
which that compiler rejects, so `audit` and `main` failed to check. They drop `pure` and keep
the row. Signatures, labels, proofs and behaviour are unchanged; the package still checks on
AILANG v0.57.4.

## 0.3.0

Three things a real flow needed. A parameter key may name every element of an array with `[]`:
`ecommerce.items[].item_id` is checked in each item, an empty array fails, and the first bad
element is named (`ecommerce.items[1].item_id missing`). A spec's `site` block may say
`checks: [datalayer]` to judge the data layer only; without it both the data layer and GA4 are
judged, as before. An event may record `live`, the version the client has put on the site: when
its last change is newer, `compare` writes `not tested` with "waiting for release" instead of a
failure that is really a release not yet made. Tests: `qa_test.ail` (20).

## 0.2.0

Scheduled tag QA. A spec can now carry a `site` block (base URL, consent buttons) and a `visits`
list: the page, consent state, steps, and the events each visit expects or forbids. `visits`
writes the run list for a browser script; `compare` reads what that script observed (dataLayer
pushes, GA4 hits on any host) and writes a QA round by an automated tester: `fail` with the
reason, `blocked` when the visit could not run, and `not tested` with a note when everything
matched, because only a person sets a pass. Events may name a `datalayer_event` that differs from
the GA4 `eventName`, or `none`. A new check key, `visits`, requires every high-priority event to be
covered. Two new proved rules: `worstOutcome` and `visitOutcome`. Tests: `qa_test.ail` (14).

## 0.1.0

First release. A tagging-specification standard kept as YAML drives three things: `check` (a
spec folder against the standard, with owner-approved deviations), `guide` (the readable
standard as Markdown) and `view` (an .xlsx with Spec, Matrix, Dictionary, History and QA rounds
tabs). `template` writes a starting standard; `audit` reports the structure of docparse-parsed
spreadsheets and documents with cell text kept behind IFC labels. Version, QA-round,
pass-by-person and retest rules carry Z3 contracts.
