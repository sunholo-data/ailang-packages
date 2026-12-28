# sunholo/retry

Pure retry/backoff policy, deterministic seed-based jitter, HTTP `Retry-After` parser, and circuit-breaker state machine (`[effects] max = []`, zero external dependencies, zero `Clock`/`Rand` effects).

## Install & Import

```ailang
import pkg/sunholo/retry/retry (
  BackoffStrategy, RetryPolicy, CircuitState, CircuitConfig,
  Fixed, Linear, Exponential,
  Closed, Open, HalfOpen,
  defaultPolicy, defaultCircuitConfig, newCircuitBreaker,
  clampDelay, delayMs, jitteredDelayMs,
  shouldRetry, isRetryableStatus, parseRetryAfterMs,
  allowRequest, recordSuccess, recordFailure
)
```

Use record-update syntax for custom policies:

```ailang
let p = { defaultPolicy() | maxAttempts: 5, jitterRatioPct: 25 };
let wait = jitteredDelayMs(p, 1, seed);
```

## Public API

- `type BackoffStrategy = Fixed | Linear | Exponential`
- `type RetryPolicy = { maxAttempts: int, baseDelayMs: int, maxDelayMs: int, strategy: BackoffStrategy, jitterRatioPct: int }`
- `type CircuitState = Closed(int) | Open(int) | HalfOpen(int)`
- `type CircuitConfig = { failureThreshold: int, recoveryTimeoutMs: int, halfOpenSuccesses: int }`
- `defaultPolicy() -> RetryPolicy ! {}`
- `defaultCircuitConfig() -> CircuitConfig ! {}`
- `newCircuitBreaker() -> CircuitState ! {}`
- `clampDelay(ms: int, maxMs: int) -> int ! {}`
- `delayMs(policy: RetryPolicy, attempt: int) -> int ! {}` — overflow-safe, bounded to `[0, policy.maxDelayMs]`.
- `jitteredDelayMs(policy: RetryPolicy, attempt: int, seed: int) -> int ! {}` — deterministic ±`jitterRatioPct`% jitter from explicit `seed` and `attempt`.
- `shouldRetry(policy: RetryPolicy, attempt: int, retryable: bool) -> bool ! {}`
- `isRetryableStatus(status: int) -> bool ! {}` — true for `408`, `429`, `500..599`.
- `parseRetryAfterMs(header: string, nowMs: int) -> Option[int] ! {}` — integer delta-seconds or RFC 9110 IMF-fixdate relative to `nowMs`.
- `allowRequest(cfg: CircuitConfig, state: CircuitState, nowMs: int) -> (bool, CircuitState) ! {}`
- `recordSuccess(cfg: CircuitConfig, state: CircuitState) -> CircuitState ! {}`
- `recordFailure(cfg: CircuitConfig, state: CircuitState, nowMs: int) -> CircuitState ! {}`

## Effects & Limitations

- `[effects] max = []` — callers supply `nowMs` and `seed` explicitly (no ambient `Clock`/`Rand`).
- `parseRetryAfterMs` handles delta-seconds and IMF-fixdate (`"Mon, 28 Dec 2026 12:00:15 GMT"`); obsolete RFC 850/asctime HTTP-date formats return `None`.

## Validation

```bash
cd packages/retry
ailang lock
ailang check --package .
ailang check --strict-bytecode retry.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits & Inspiration

Pure backoff curves, deterministic jitter, and retry predicates are inspired by **Python tenacity** and **backoff**, with `Retry-After` parsing following **RFC 9110** (delta-seconds and IMF-fixdate) and a Closed/Open/HalfOpen state machine inspired by **Michael Nygard's Circuit Breaker pattern** (*Release It!*).

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
