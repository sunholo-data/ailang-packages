# sunholo/decode

Pure zero-dependency composable JSON decoder and validator combinators over `std/json` (`! {}`).

## Quick start

```ailang
import std/json (decode)
import pkg/sunholo/decode/decode (
  field, optionalField, decodeString, decodeExactInt, inRangeInt, andThen, combine3, formatErrors
)

match decode(raw) {
  Err(e) => Err(e),
  Ok(j) =>
    match combine3(
      field("name", decodeString, j),
      field("age", \v. andThen(\n. inRangeInt(0, 150, n), decodeExactInt(v)), j),
      optionalField("email", decodeString, j),
      \name age email. { name: name, age: age, email: email }
    ) {
      Ok(user) => Ok(user),
      Err(errs) => Err(formatErrors(errs))
    }
}
```

## Exported API (`sunholo/decode/decode`)

- **Type:** `DecodeError = { path: string, expected: string, actual: string, message: string }`
- **Errors:** `makeError`, `prefixErrors`, `formatError`, `formatErrors`
- **Primitives:** `decodeString`, `decodeInt`, `decodeExactInt`, `decodeFloat`, `decodeBool`, `decodeNull`, `decodeEnum`
- **Combinators:** `field`, `optionalField`, `fieldWithDefault`, `atIndex`, `listOf`, `mapResult`, `andThen`, `oneOf`, `atPath`, `combine2`, `combine3`, `combine4`
- **Validators:** `inRangeInt`, `inRangeFloat`, `minLen`, `maxLen`, `nonEmpty`, `oneOfStrings`

## Notes

- `decodeExactInt` preserves full 64-bit `JInt` precision and rejects `JNumber` values that are fractional or exceed `±(2^53 - 1)` where IEEE-754 float64 loses integer precision.
- `combine2`/`combine3`/`combine4` and `listOf` accumulate ALL errors rather than failing on the first error.
- Notice `atIndex` is used instead of `index` to avoid shadowing ambiguities.

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode decode.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits & Inspiration

Composable validation and error-accumulating JSON decoding are inspired by **Pydantic**, **R checkmate**, and **Elm `Json.Decode`** combinators, with exact integer guards aligned to the **IEEE 754** float64 safe integer range.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
