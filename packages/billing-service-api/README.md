# sunholo/billing_service_api

Serve billing routes for checkout, the customer portal, proposals, Stripe webhooks and entitlements. The package allows `Net`, `FS`, `Env`, `IO` and `Clock`. Account routes need a Firebase ID token in `Authorization: Bearer`.

From an AILANG project beside the `ailang-packages` checkout, run

```bash
ailang add --path ../ailang-packages/packages/billing-service-api
ailang lock
```

Read the JSON returned by `GET /billing/config` without starting a server. This handler needs only `Env`.

```ailang
import pkg/sunholo/billing_service_api/config_handler (handleGetConfig)

export func config() -> string ! {Env} = handleGetConfig()
```

With `STRIPE_PRICE_MAP=price_42=pro_monthly`, the response includes `price_42` under `prices.pro_monthly`. The mode defaults to `test` when `STRIPE_MODE` is unset.

The `checkout_handler` and `portal_handler` modules create sessions. Use `proposal_handler` for proposals and approval links, `webhook_handler` for Stripe events and `entitlements_handler` for the current user's permissions.

See [AGENT.md](AGENT.md) for routes and deployment settings.
