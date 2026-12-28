# sunholo/msgpack — Agent Guide

Layer 2 pure MessagePack binary codec package (`[effects] max = []`, zero external package dependencies).

Requires AILANG >=1.8.0 (Core-3 std/bytes + std/deflate; this package uses Core-3 `std/bytes`). Local development keeps `ailang = ">=1.6.4"` in `ailang.toml`.

## Import Paths

```ailang
import pkg/sunholo/msgpack/types (MsgPackValue, MpNil, MpBool, MpInt, MpFloat, MpStr, MpBin, MpArray, MpMap, MsgPackError, UnexpectedEof, NeverUsedByte, UnsupportedTag, IntegerOverflow, TrailingBytes, InvalidHex, DepthLimitExceeded, errorMessage, valueEquals, typeTag)
import pkg/sunholo/msgpack/codec (encode, decode, decodeAt, decodeWithMaxDepth, toHex, fromHex)
```

## Module Signatures

### `sunholo/msgpack/types`

- `type MsgPackValue = MpNil | MpBool(bool) | MpInt(int) | MpFloat(float) | MpStr(string) | MpBin(bytes) | MpArray([MsgPackValue]) | MpMap([(MsgPackValue, MsgPackValue)])`
- `type MsgPackError = UnexpectedEof(int) | NeverUsedByte(int) | UnsupportedTag(int) | IntegerOverflow(int) | TrailingBytes(int) | InvalidHex(string) | DepthLimitExceeded(int)`
- `errorMessage(e: MsgPackError) -> string` — human-readable diagnostic string.
- `typeTag(v: MsgPackValue) -> string` — `"nil"`, `"bool"`, `"int"`, `"float"`, `"str"`, `"bin"`, `"array"`, or `"map"`.
- `valueEquals(a: MsgPackValue, b: MsgPackValue) -> bool` — structural equality (including `bytes` byte-for-byte via `std/bytes.toInts` and nested arrays/maps).

### `sunholo/msgpack/codec`

- `encode(v: MsgPackValue) -> bytes` — canonical shortest-form MessagePack encoding (big-endian wire format).
  - Non-negative ints encode as positive fixint (`0..127`), `uint8`, `uint16`, `uint32`, or `uint64` (`0xcf`).
  - Negative ints encode as negative fixint (`-32..-1`), `int8`, `int16`, `int32`, or `int64` (`0xd3`).
  - Floats encode as IEEE 754 `float64` (`0xcb`).
  - Strings encode as `fixstr`/`str8`/`str16`/`str32` (UTF-8 byte length).
  - Binary encodes as `bin8`/`bin16`/`bin32`.
  - Arrays encode as `fixarray`/`array16`/`array32`.
  - Maps encode as `fixmap`/`map16`/`map32`.
- `decode(b: bytes) -> Result[MsgPackValue, MsgPackError]` — decodes exactly one MessagePack value with default max nesting depth `64`; returns `Err(TrailingBytes(n))` if unconsumed bytes remain.
- `decodeAt(b: bytes, offset: int) -> Result[(MsgPackValue, int), MsgPackError]` — decodes one value starting at `offset`, returning `(value, nextOffset)`.
- `decodeWithMaxDepth(b: bytes, offset: int, maxDepth: int) -> Result[(MsgPackValue, int), MsgPackError]` — offset-based decoder with caller-supplied nesting depth cap.
- `toHex(v: MsgPackValue) -> string` — lowercase hex of `encode(v)`.
- `fromHex(s: string) -> Result[MsgPackValue, MsgPackError]` — decodes hex string (lowercase or uppercase) via `std/bytes.fromHex` then `decode`.

## Limitations

- `ext` / `fixext` (`0xc7..0xc9`, `0xd4..0xd8`) return `Err(UnsupportedTag(tag))`.
- `uint64` values with the high bit set (`>= 2^63`) return `Err(IntegerOverflow(offset))` because AILANG `int` is signed 64-bit.
- `0xc1` returns `Err(NeverUsedByte(offset))`.
- `float32` (`0xca`) is supported on decode (widened to `float`), and `encode` always emits `float64` (`0xcb`).
- `decode` does not enforce UTF-8 validity beyond `std/bytes.toString`.

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode types.ail
ailang check --strict-bytecode codec.ail
ailang test --package .
HOME=/tmp AILANG_DEV_STDLIB=1 ailang pkg quality --strict .
```

## Credits & Inspiration

Codec ergonomics inspired by `msgpack-python`, implementing the MessagePack binary serialization specification with IEEE 754 float64 encoding (and float32 decoding).

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
