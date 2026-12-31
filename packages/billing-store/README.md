# sunholo/billing_store

Read and write billing records in Firestore. The package allows `IO`, `Net`, `FS` and `Env`. Customer lookups use `Net`, `FS` and `Env`.

From an AILANG project beside the `ailang-packages` checkout, run

```bash
ailang add --path ../ailang-packages/packages/billing-store
ailang lock
```

Look up a Stripe customer ID by principal, preserving Firestore errors.

```ailang
import pkg/sunholo/billing_store/customers_repo (getCustomer)
import std/result (Ok, Err)

export func customerId(principal: string) -> Result[string, string] ! {Net, FS, Env} =
  if principal == "" then Err("Missing principal")
  else match getCustomer(principal) {
    Ok(customer) => Ok(customer.stripeCustomerId),
    Err(message) => Err(message)
  }
```

Use `subscriptions_repo`, `entitlements_repo`, `proposals_repo` and `events_repo` for the corresponding records. For concurrent counters, use `usage_repo`’s atomic `incrementUsage` or `incrementDailyUsage`. Calling `putUsage` replaces the entire period document.

See [AGENT.md](AGENT.md) for Firestore configuration.
