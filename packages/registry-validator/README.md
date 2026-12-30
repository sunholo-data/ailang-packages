# sunholo/registry_validator

Check a package directory for required manifest fields and AILANG source
files, then read the result as JSON.
The effect ceiling is `IO, FS`.

Run these commands from a project next to the `ailang-packages` checkout.

```bash
ailang add --path ../ailang-packages/packages/registry-validator
ailang lock
```

```ailang
import pkg/sunholo/registry_validator/validate (validatePackage)

export func main() -> string ! {IO, FS} {
  validatePackage(".")
}
```

`validatePackage` returns an encoded string. Decode it to inspect `valid`
and `errors`. The `validate` module also exposes pure checks such as
`hasRequiredFields` and `isAilFile`. Use `generateMetadata` and
`generateIndexEntry` from `metadata` to build registry records.

See [AGENT.md](AGENT.md) for deployment notes. Use the underscore in
`registry_validator` for package imports as shown above.
