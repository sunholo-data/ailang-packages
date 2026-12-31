# sunholo/path

Manipulate POSIX paths and match glob patterns as strings. No filesystem access or other effects are required.

```sh
ailang install sunholo/path@latest
```

Save this as `example_test.ail` in your package and run `ailang test example_test.ail`.

```ailang
module local/example/example_test

import pkg/sunholo/path/posix (normalize)
import pkg/sunholo/path/glob (globMatch)

test "match a source file after resolving parent segments" {
  let file = normalize("src/tmp/../main.ail");
  file == "src/main.ail" && globMatch("src/*.ail", file)
}
```

Use `posix` to join paths, split extensions, or compute relative paths. The `glob` module provides `globFilter` to select matching paths from a list you supply.

See [AGENT.md](AGENT.md) for the full API.
