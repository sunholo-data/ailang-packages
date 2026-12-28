# Porting policy: sources, licences and credit

This applies to any package that takes an interface, a method, code or data from
another project. The aim is a record that is accurate and easy to check.

## What you may use

- **MIT, BSD, Apache 2.0 and similar licences.** You may port the code directly.
  Keep the copyright line and the licence notice, and say what you changed.
- **GPL and LGPL** (R itself and many R packages, for example). Do not open the
  source. Work from papers and documentation, and compare answers only. Licensing a
  package compatibly instead is the maintainers' decision, so ask first.
- **Restrictive or unclear terms** (book code, "non-commercial", no licence at all).
  Do not use the code. Use the original paper or a permissively licensed version.
- **Share-alike text and samples** (Wikipedia, Stack Overflow, the CommonMark
  specification's examples). Read them to learn; do not copy code, prose or test
  tables from them into an Apache-2.0 package.
- **Data** (colour tables, time zones, Unicode tables, test data sets) has its own
  licence. Check it separately from the code around it.

Check the licence at the exact version you used, in that project's own repository or
release, and note the link. Do not rely on memory.

## Record sources while you write

Write down each source when you open it, not afterwards. For every package keep:

1. A `CREDITS.toml` next to `ailang.toml`, with one entry per project or paper:
   name, version, link, authors as the project names them, licence, and the
   relationship (below).
2. A matching `## Credits` section in `AGENT.md`, which is shipped to users.
3. The full licence notice of anything ported or close to a permissive source, in the
   `## Third-party notices` section of `AGENT.md`. `ailang publish` ships `AGENT.md`,
   `CHANGELOG.md`, the manifest, `.ail` files and `assets/`; a separate `NOTICE` or
   `LICENSE` file in the package directory does not reach users.
4. `[metadata] inspired_by` in `ailang.toml`, as short strings that name the
   relationship.

Relationships, from strongest to weakest:

| Relationship | Meaning |
|---|---|
| `ported from` | Written by translating that code |
| `close to` | Not translated on purpose, but recognisably similar to that code |
| `data from` | Tables or constants taken from that project |
| `specification` | Implements that standard |
| `method from` | Implements a published method |
| `interface modelled on` | Names, options or behaviour follow it; the code does not |
| `general inspiration` | Named as an influence; no specific borrowing was found |
| `answers checked against` | That program was really run and its output compared |

## Say only what you can show

- Do not write "clean-room" or "no copied code". A language model may have been
  trained on the original, so nobody can promise it. Say what was opened and what was not.
- Write "checked against SciPy" only if SciPy was run. Record its version and the
  command. If the expected values come from your own formula, say that.
- "Unknown" is a good answer. An unsupported claim is not.
- Do not suggest that another project endorses, maintains or is part of a package here.

## Compare speed as well as answers

When you compare with an original program, record how long both took on the same input,
together with the versions and the machine.
