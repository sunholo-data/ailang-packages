# Changelog — sunholo/retry

## 0.1.0

Initial pure Layer 1 release of `sunholo/retry`:

- `BackoffStrategy` (`Fixed | Linear | Exponential`), `RetryPolicy`, and `defaultPolicy()` using `{ defaultPolicy() | ... }` record-update idiom.
- Overflow-safe `clampDelay`, `delayMs`, and deterministic explicit-seed `jitteredDelayMs` (zero `Rand`/`Clock` effects).
- `shouldRetry` and `isRetryableStatus` (408, 429, 5xx).
- `parseRetryAfterMs(header, nowMs)` supporting delta-seconds and RFC 9110 IMF-fixdate HTTP-dates.
- `CircuitState` (`Closed | Open | HalfOpen`), `CircuitConfig`, `defaultCircuitConfig`, `newCircuitBreaker`, `allowRequest`, `recordSuccess`, `recordFailure`.
- Z3-verified contracts for bounds, overflow safety, and state transitions plus property tests.
