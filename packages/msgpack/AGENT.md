# sunholo/msgpack — Agent Guide

Layer 2 pure MessagePack binary codec package (`[effects] max = []`, zero external package dependencies).

Requires AILANG >=1.9.0 (`std/bytes`, including `toStringChecked`).

## Import Paths

```ailang
import pkg/sunholo/msgpack/types (MsgPackValue, MpNil, MpBool, MpInt, MpFloat, MpStr, MpBin, MpArray, MpMap, MsgPackError, UnexpectedEof, NeverUsedByte, UnsupportedTag, IntegerOverflow, TrailingBytes, InvalidHex, DepthLimitExceeded, InvalidUtf8, errorMessage, valueEquals, typeTag)
import pkg/sunholo/msgpack/codec (encode, decode, decodeAt, decodeWithMaxDepth, toHex, fromHex)
```

## Module Signatures

### `sunholo/msgpack/types`

- `type MsgPackValue = MpNil | MpBool(bool) | MpInt(int) | MpFloat(float) | MpStr(string) | MpBin(bytes) | MpArray([MsgPackValue]) | MpMap([(MsgPackValue, MsgPackValue)])`
- `type MsgPackError = UnexpectedEof(int) | NeverUsedByte(int) | UnsupportedTag(int) | IntegerOverflow(int) | TrailingBytes(int) | InvalidHex(string) | DepthLimitExceeded(int) | InvalidUtf8(int)`
- `errorMessage(e: MsgPackError) -> string` — human-readable diagnostic string.
- `typeTag(v: MsgPackValue) -> string` — `"nil"`, `"bool"`, `"int"`, `"float"`, `"str"`, `"bin"`, `"array"`, or `"map"`.
- `valueEquals(a: MsgPackValue, b: MsgPackValue) -> bool` — structural equality (including `bytes` byte-for-byte via `std/bytes.toHex` and nested arrays/maps).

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
- `decode` validates UTF-8 (RFC 3629) for all `str` payloads (`fixstr`, `str8`, `str16`, `str32`) via `std/bytes.toStringChecked` and returns `Err(InvalidUtf8(offset))` for invalid byte sequences (arbitrary byte payloads must use `bin`).

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode types.ail
ailang check --strict-bytecode codec.ail
ailang test --package .
HOME=/tmp AILANG_DEV_STDLIB=1 ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [MessagePack specification](https://github.com/msgpack/msgpack) | specification | Type tags and encoding rules | Sadayuki Furuhashi and contributors | [not stated in the repository](https://github.com/msgpack/msgpack) |
| [msgpack-python](https://github.com/msgpack/msgpack-python) 1.2.4 | general inspiration | Encode and decode functions in general | Inada Naoki | [Apache-2.0](https://github.com/msgpack/msgpack-python/blob/v1.2.4/COPYING) |

Publications and standards:

- Furuhashi, S. and contributors. MessagePack specification. <https://github.com/msgpack/msgpack/blob/master/spec.md> — Binary format.

Expected values in the tests: bytes assembled from the format rules with Python's `struct`; they are not official test vectors.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/msgpack) holds the same list for programs.
