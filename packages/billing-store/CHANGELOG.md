# Changelog

## 0.11.0

A failed read no longer looks like a missing record.

- `lookup.isMissing(error)` tells whether a `get*` error means the record does not exist.
- `getUsage` and `isEventProcessed` return `Err` when Firestore cannot be read. Before, they answered zero usage and "not processed". A record that does not exist still gives those answers.

## 0.10.1

`isEventProcessed` and `getSubscription` read their stored booleans correctly. Before, both always read `false`.

## 0.10.0

Atomic usage counters. Depends on sunholo/firestore 0.8.0.

- `usage_repo.incrementUsage(principalId, period, [{field, by}])` and
  `incrementDailyUsage(principalId, day, ...)` (`usage/{pid}/days/{day}`, new):
  atomic adds that return each counter's value after the add, for enforcing
  limits without the read-then-write race (DocParse's AI cap reached 502 of 500
  that way). Negative `by` refunds.
- `putUsage` is unchanged but now documented for what it does: it overwrites
  the whole period document, erasing fields Usage does not carry and losing
  concurrent updates. Counters must not go through it.

## 0.9.5

All six repositories import `length` from `std/string` for their `requires` clauses. Depends on billing_entitlements 0.4.3 and billing_proposals 0.3.3. The storage code is unchanged.

Earlier AILANG releases never type-checked `requires`/`ensures` clauses, so these mistakes compiled. sunholo-data/ailang#2283 type-checks them. Once it ships, every program that imports this package would fail to compile. The fix also compiles on the current release, v0.60.2.

## 0.9.4

Builds again on current AILANG. 0.9.3 was published against `sunholo/firestore` 0.7.2, whose
`client.ail` fails AILANG's strict check (`STRICT_FALLBACK_001`), so all six repositories failed to
compile. This release depends on firestore 0.7.3. The billing code is unchanged.
