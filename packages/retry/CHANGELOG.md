# Changelog — sunholo/retry

## 0.1.2

- The guide and the comment say what to pass: `shouldRetry` takes the number of attempts made so far, `delayMs` and `jitteredDelayMs` count from 0. Passing the same 0-based number to both made one attempt more than `maxAttempts`. No behaviour change.
- The package holds its licence text, and `ailang.toml` lists its sources.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

Initial pure Layer 1 release of `sunholo/retry`:

- `BackoffStrategy` (`Fixed | Linear | Exponential`), `RetryPolicy`, and `defaultPolicy()` using `{ defaultPolicy() | ... }` record-update idiom.
- Overflow-safe `clampDelay`, `delayMs`, and deterministic explicit-seed `jitteredDelayMs` (zero `Rand`/`Clock` effects).
- `shouldRetry` and `isRetryableStatus` (408, 429, 5xx).
- `parseRetryAfterMs(header, nowMs)` supporting delta-seconds and RFC 9110 IMF-fixdate HTTP-dates.
- `CircuitState` (`Closed | Open | HalfOpen`), `CircuitConfig`, `defaultCircuitConfig`, `newCircuitBreaker`, `allowRequest`, `recordSuccess`, `recordFailure`.
- Z3-verified contracts for bounds, overflow safety, and state transitions plus property tests.
