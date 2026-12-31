# sunholo/diff

Compare text by line or token and generate unified patches. All operations are pure and require no effects.

```sh
ailang install sunholo/diff@latest
```

Save this as `example_test.ail` in your package and run `ailang test example_test.ail`.

```ailang
module local/example/example_test

import pkg/sunholo/diff/diff (diffLines, diffStats)

test "count a replacement as a deletion and an insertion" {
  let changes = diffStats(diffLines("red\nblue", "red\ngreen"));
  changes.equal == 1 && changes.deleted == 1 && changes.inserted == 1
}
```

The `diff` module also compares string lists with `diffList`. Use `applyOps` to replay edits against a list or `unifiedDiff` to format a patch from two texts.

See [AGENT.md](AGENT.md) for the full API.
