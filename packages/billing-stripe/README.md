# sunholo/billing_stripe

Create Stripe customers and sessions, verify webhook signatures and translate events into subscription changes. The package allows `Net` and `Env`. Event mapping is pure.

From an AILANG project beside the `ailang-packages` checkout, run

```bash
ailang add --path ../ailang-packages/packages/billing-stripe
ailang lock
```

For a completed checkout, pass the event's `data` field to the mapper. This example uses a sample payload and returns `Ok("sub_42")`.

```ailang
import pkg/sunholo/billing_stripe/stripe_event_mapper (mapEventToStateChange)
import std/json (jo, kv, js)
import std/result (Ok, Err)

export pure func subscription() -> Result[string, string] =
  let data = jo([kv("object", jo([kv("subscription", js("sub_42"))]))])
  in match mapEventToStateChange("checkout.session.completed", data) {
    Ok(change) => Ok(change.subscriptionId),
    Err(message) => Err(message)
  }
```

For incoming webhooks, call `verifyWebhook` from `stripe_webhook` with the signature header and raw body before mapping the event. Use `stripe_customer`, `stripe_checkout` and `stripe_portal` for Stripe API calls.

See [AGENT.md](AGENT.md) for configuration and function signatures.
