# Changelog

## 0.3.0

- Every line says when it was written, as `timestamp`. **Breaking:** the functions of `store` that write need `Clock` for it, so add it to the effects of yours that call them.

## 0.2.2

- Uses `sunholo/compaction` 0.2.2, which no longer leaves results out when the model wrote no notes on them.

## 0.2.1

- With `sunholo/compaction` 0.2.1.

## 0.2.0

- Going back to an earlier message, in a new session: `turn` notes each message, `turns` lists them, `rewind` makes the new session.
- `changesAt` says how many file changes to keep, for `backTo` of `sunholo/undo`. `turnRows`, `pickTurn` and `rewindNews` are the words
  for the person and the model.
- `typed` has a meaning now, so don't use it for lines of your own. Older sessions can still be read, and older versions can read new ones.

## 0.1.1

- Uses `sunholo/compaction` 0.2.0, which shortens new results that don't fit. Session files stay the same.

## 0.1.0

First release, taken from the coding agent Oh My AILANG.

- `store`: one file for each conversation, added to as it happens; finds the newest one for a folder.
- `file`: what the file holds. Pure.
