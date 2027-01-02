# Changelog

## 0.2.0

- Fix: validate UTF-8 in decoded MessagePack string values (`fixstr`, `str8`, `str16`, `str32`) via `std/bytes.toStringChecked` (AILANG >= 1.9.0), rejecting invalid UTF-8 byte sequences with `Err(InvalidUtf8(offset))` instead of silently substituting U+FFFD. Fixes all 4 remaining non-UTF-8 cases in `reference-checks/RESULTS.md` (2123/2123).
- Breaking: added `InvalidUtf8(int)` constructor to `MsgPackError` (exhaustive matches on `MsgPackError` must handle `InvalidUtf8`).
- Fix: `errorMessage(UnsupportedTag(tag))` now formats byte tags in two-digit hexadecimal (e.g. `0xd4`) rather than decimal with a `0x` prefix (e.g. `0x212`).

## 0.1.2

- `AGENT.md`: the AILANG version needed is 1.7.0, as `ailang.toml` says, not 1.8.0. No behaviour change.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: bytes assembled from the format rules with Python's `struct`; they are not official test vectors.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

- Initial Layer 2 pure binary codec release (`[effects] max = []`, zero external package dependencies).
- `sunholo/msgpack/types`: `MsgPackValue` ADT (`MpNil`, `MpBool`, `MpInt`, `MpFloat`, `MpStr`, `MpBin`, `MpArray`, `MpMap`), `MsgPackError` ADT, `errorMessage`, `valueEquals`, `typeTag`.
- `sunholo/msgpack/codec`: canonical shortest-form `encode(v: MsgPackValue) -> bytes`, strict `decode(b: bytes) -> Result[MsgPackValue, MsgPackError]`, offset-based `decodeAt`, and hex convenience helpers `toHex`/`fromHex`.
- Supports positive/negative fixint, `uint8`/`uint16`/`uint32`/`uint64` (within signed 64-bit range), `int8`/`int16`/`int32`/`int64`, `float64` (plus `float32` decode), `fixstr`/`str8`/`str16`/`str32`, `bin8`/`bin16`/`bin32`, `fixarray`/`array16`/`array32`, `fixmap`/`map16`/`map32`, `nil`, and `bool`.
- Frozen official MessagePack hex oracle vectors and round-trip property tests.
