# sunholo/retry

Calculate backoff delays and track circuit breaker state with no effects. Your application handles requests, sleeping, and timekeeping.

```sh
ailang install sunholo/retry@latest
```

Save this as `example_test.ail` in your package and run `ailang test example_test.ail`.

```ailang
module local/example/example_test

import pkg/sunholo/retry/retry (defaultPolicy, shouldRetry, delayMs)

test "wait half a second after the second retryable failure" {
  let policy = defaultPolicy();
  let made = 2;
  shouldRetry(policy, made, true) && delayMs(policy, made - 1) == 500
}
```

In `retry`, `shouldRetry` takes the number of attempts already made. The first delay has index zero. Use `jitteredDelayMs` with a seed, `parseRetryAfterMs` for HTTP guidance, and `recordFailure` or `recordSuccess` to update a circuit breaker.

See [AGENT.md](AGENT.md) for the full API.
