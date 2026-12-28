# Changelog — sunholo/decode

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- No behaviour change.

## 0.1.0

- feature: initial pure zero-dependency composable JSON decoder and validator package (`sunholo/decode/decode`).
- Primitive decoders: `decodeString`, `decodeInt`, `decodeExactInt` (rejects fractional and precision-loss floats outside 53-bit exact range while preserving `JInt`), `decodeFloat`, `decodeBool`, `decodeNull`, `decodeEnum`.
- Structural combinators: `field`, `optionalField`, `fieldWithDefault`, `atIndex`, `listOf` (accumulates all element errors), `mapResult`, `andThen`, `oneOf`, `atPath`, and error-accumulating `combine2`/`combine3`/`combine4`.
- Validators: `inRangeInt`, `inRangeFloat`, `minLen`, `maxLen`, `nonEmpty`, `oneOfStrings`, plus `makeError`, `prefixErrors`, `formatError`, `formatErrors`.
