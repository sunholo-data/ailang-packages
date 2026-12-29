# Changelog — sunholo/uri

## 0.3.0

- `Uri.query` is now `Option[string]`: the query exactly as written, percent-encoded. It was a list of decoded pairs, which `format` had to write anew, so `?y` became `?y=`, and `/`, `:` and `+` were rewritten. That breaks a signed address. **Code that reads `u.query` as a list should call the new `queryParams(u)`.**
- `withQuery`, `withQueryParams` and `removeQuery` leave the other parameters exactly as written.
- A bare `?` is kept, also when it is the reference in `resolveRelative`.

## 0.2.0

**Security fix. Upgrade from 0.1.0 and 0.1.1.** Those versions decoded `%XX` in paths and
fragments and never encoded it again, so encoded characters became live ones:

- `format(parse("http://e.com/a%0D%0AX-Evil:%201"))` held a real line break, which can add a
  header where the address is written into a request or a `Location` header.
- `%3F`, `%23` and `%2F` became `?`, `#` and `/`; `%00` became NUL; `%20` a space.
- `resolveRelative` treated `x%2F..%2F..%2Fy` and `%2e%2e/y` as real `..` steps.

What changed:

- `Uri.path` and `Uri.fragment` are now percent-encoded, as written in the address.
  **If you read them as decoded text, change that code**; `AGENT.md` shows how.
- `format` percent-encodes whatever a field may not hold, so a hand-made `Uri` cannot add a line
  break or run into the next component. A path that starts with `//` and has no host is written
  `/.//...`, so it cannot be read as a host.
- Two new fields in `Uri`: `userinfo` and `hasAuthority`. **Code that writes a whole `Uri` record
  must add them**; `{ u | path: ... }` is unaffected. Without them `user:pw@` was dropped and
  `file:///etc/hosts` became `file:/etc/hosts`. `format` now writes `user:pw@` back: use
  `{ u | userinfo: "" }` before logging or showing an address.
- `mailto:`, `urn:`, `tel:` and other addresses without `//` keep their content.
- `parse` refuses more: two `@` before the host, `[...]` that is not an IP address, and invalid
  characters in user information. Non-ASCII text is percent-encoded, also in host names.
- RFC 3986 details: an empty reference drops the base's fragment; `#a?b` no longer clears the
  base's query; empty path segments are kept (`/a//b`).
- `expandTemplate`: `{+var}` and `{#var}` keep `%XX` that is already there (RFC 6570 3.2.3).

Unchanged: queries are decoded into pairs and written back encoded, so `?y` becomes `?y=`.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: Python 3.14.5 `urljoin` for eight relative references, and examples from RFC 3986 and RFC 6570.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

Initial pure Layer 1 release of `sunholo/uri`:

- `Uri` record and `UriError` ADT built over pure `std/net` (`parseUrl`, `parseQuery`, `urlEncode`).
- `parse`, `format` (including IPv6 bracket handling and scheme-relative URLs).
- RFC 3986 §5.2.4 `normalizeDotSegments`, `joinPath`, and §5.2.2 `resolveRelative` matching Python `urllib.parse.urljoin`.
- Order-preserving query builders: `withQuery`, `withQueryParams`, `removeQuery`, `withoutFragment`.
- RFC 6570 Level 1–3 URI template expander `expandTemplate` (`{var}`, `{+var}`, `{#var}`, `{.var}`, `{/var}`, `{;var}`, `{?var}`, `{&var}`, multi-variable lists, omitted undefined vars).
- Frozen Python `urllib.parse` and RFC 6570 specification oracle tests plus property tests.
