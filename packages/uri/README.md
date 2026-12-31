# sunholo/uri

Parse and edit URI components while preserving percent escapes. No network access or other effects are required.

```sh
ailang install sunholo/uri@latest
```

Save this as `example_test.ail` in your package and run `ailang test example_test.ail`.

```ailang
module local/example/example_test

import std/result (Ok, Err)
import pkg/sunholo/uri/uri (parse, withQuery, format)

test "add a page number before the fragment" {
  match parse("https://example.org/items#list") {
    Ok(u) => format(withQuery(u, "page", "2")) == "https://example.org/items?page=2#list",
    Err(_) => false
  }
}
```

The `uri` module exposes decoded query pairs through `queryParams`. Use `resolveRelative` to follow a relative reference or `expandTemplate` to fill URI templates.

See [AGENT.md](AGENT.md) for the full API.
