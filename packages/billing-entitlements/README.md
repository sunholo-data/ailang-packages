# sunholo/billing_entitlements

Resolve a subscription into permissions and check monthly quotas. The package is pure (`max = []`), so the caller supplies the plan catalog and usage counts.

From an AILANG project beside the `ailang-packages` checkout, run

```bash
ailang add --path ../ailang-packages/packages/billing-entitlements
ailang lock
```

For a free plan with ten monthly requests, eight used leaves two. Once usage reaches the limit, the remaining count stays at zero.

```ailang
import pkg/sunholo/billing_entitlements/plan (parseCatalog)
import pkg/sunholo/billing_entitlements/entitlement (freeEntitlements)
import pkg/sunholo/billing_entitlements/quota_policy (remainingRequests)

export pure func remaining(used: int) -> int
  requires { used >= 0 }
  ensures { result >= 0 && result <= 10 }
=
  let plans = parseCatalog("[{\"key\":\"free\",\"monthlyRequestLimit\":10}]")
  in remainingRequests(freeEntitlements("user_42", plans), used)
```

For paid plans, use `entitlement.resolveEntitlements`. The `capability_check` module checks an operation against permissions and quotas, and `usage_policy` computes and applies usage deltas.

See [AGENT.md](AGENT.md) for the full catalog format.
