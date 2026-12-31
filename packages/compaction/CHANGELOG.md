# Changelog

## 0.2.2

- Fixed: old results were left out even when the model had written no notes on them, so it had to read them again. Now it is asked once more, for
  notes only, and after that for a summary.

## 0.2.1

- `tooLong` knows how Gemini says it.

## 0.2.0

- New results that are too big to fit are shortened. The model gets the start and end of each. Before, they went whole, so one step
  that read many files could pass the limit, and a provider's refusal could not be recovered.
- `recall` takes `from`, to get the part that was not shown.
- `makeRoom` may return two entries to add, where it returned at most one.

## 0.1.0

First release, taken from the coding agent Oh My AILANG.

- `log`: a conversation as a list that only grows, and `sent`, what the model gets of it.
- `room`: `makeRoom` leaves out old tool results, then has a summary stand in for the older part. `recall` brings a result back.
- `rules`: the decisions, proven with `ailang verify`.
