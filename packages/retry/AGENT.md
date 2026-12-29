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

**Counting attempts.** After `made` failed attempts (1, 2, ...), ask `shouldRetry(p, made, retryable)` and
wait `delayMs(p, made - 1)`. With the default policy that is 4 attempts with waits of 250, 500 and 1000 ms.
Passing `made - 1` to `shouldRetry` as well gives one attempt too many.

## Public API

- `type BackoffStrategy = Fixed | Linear | Exponential`
- `type RetryPolicy = { maxAttempts: int, baseDelayMs: int, maxDelayMs: int, strategy: BackoffStrategy, jitterRatioPct: int }`
- `type CircuitState = Closed(int) | Open(int) | HalfOpen(int)`
- `type CircuitConfig = { failureThreshold: int, recoveryTimeoutMs: int, halfOpenSuccesses: int }`
- `defaultPolicy() -> RetryPolicy ! {}`
- `defaultCircuitConfig() -> CircuitConfig ! {}`
- `newCircuitBreaker() -> CircuitState ! {}`
- `clampDelay(ms: int, maxMs: int) -> int ! {}`
- `delayMs(policy: RetryPolicy, attempt: int) -> int ! {}` — `attempt` counts from 0; overflow-safe, bounded to `[0, policy.maxDelayMs]`.
- `jitteredDelayMs(policy: RetryPolicy, attempt: int, seed: int) -> int ! {}` — deterministic ±`jitterRatioPct`% jitter from explicit `seed` and `attempt`.
- `shouldRetry(policy: RetryPolicy, attempt: int, retryable: bool) -> bool ! {}` — `attempt` is the number of attempts made so far, so `maxAttempts` is the total.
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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [circuitbreaker](https://pypi.org/project/circuitbreaker/2.3.0/) 2.3.0 | interface modelled on | Default limits and setting names of the circuit breaker (likely influence) | Fabian Fuelling | [BSD-3-Clause](https://pypi.org/project/circuitbreaker/2.3.0/) |
| [Tenacity](https://github.com/jd/tenacity) 9.2.1 | general inspiration | fixed, incrementing and exponential waits with a maximum | Julien Danjou and contributors | [Apache-2.0](https://github.com/jd/tenacity/blob/9.2.1/LICENSE) |
| [backoff](https://github.com/litl/backoff) 2.2.1 | general inspiration | Exponential backoff with jitter | Bob Green; litl, LLC | [MIT](https://github.com/litl/backoff/blob/v2.2.1/LICENSE) |

Publications and standards:

- Nygard, M. T. (2007). Release It! Design and Deploy Production-Ready Software. Pragmatic Bookshelf. — Circuit breaker with closed, open and half-open states.
- Fielding, R., Nottingham, M. & Reschke, J. (eds.) (2022). HTTP Semantics. RFC 9110, IETF. <https://www.rfc-editor.org/rfc/rfc9110> — Retry-After header and HTTP dates.
- Knuth, D. E. The Art of Computer Programming, Volume 2: Seminumerical Algorithms, 3rd ed. Addison-Wesley. — Constants of the 64-bit MMIX generator, used for seeded jitter.

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/retry) holds the same list for programs.
