# Changelog

## 0.6.3

When billing records cannot be read, requests fail with 502 and the webhook asks Stripe to send the event again. Before:

- `GET /billing/me/entitlements` answered a free plan with no usage.
- Checkout created a second Stripe customer.
- The portal and proposal routes answered 404.

Checkout also fails if a new customer cannot be saved.

## 0.6.2

Built with billing_stripe 0.1.10, so a saved subscription has its period dates and shows a pending cancellation.

## 0.6.1

Two settings now matter to every deployment:

- `BILLING_CORS_ORIGINS` lists the sites that `successUrl`, `cancelUrl` and `returnUrl` may use, separated by spaces.
- `STRIPE_PRICE_MAP` sells the first price listed for each plan, the one `GET /billing/config` returns. Keep older prices after it, so existing subscribers keep their plan.

The Stripe webhook checks the event's age, accepts its signature header in any case, and fails when an event cannot be recorded, so Stripe sends it again. `checkout.session.completed` no longer resets the plan that the subscription events set.

## 0.6.0

Requests and replies have a new shape. Update clients together with the service.

- The account and email come from the Firebase ID token in `Authorization: Bearer`. Handlers take no account ID parameter.
- Request bodies are plain JSON objects, not `args` lists. `GET /billing/me/entitlements` takes `?period=2026_12`.
- Replies are plain JSON. Errors are `{"error": "..."}` with status 400, 401, 404, 409, 502 or 503.
- The service chooses `proposalId` and `createdAt`. Send `requestId` to make a repeat return the same proposal.
- `/billing/proposals/{id}` and `/billing/proposals/{id}/approval-link` now match. The earlier `:id` spelling did not.
- Serve with `--routes-only` and `--caps Net,FS,Env,IO,Clock`.

The Stripe webhook is unchanged.

## 0.5.13

`webhook_handler.handleStripeWebhook` no longer carries a `requires { strLength(request.body) > 0 }`
clause; the empty-body precondition is checked at runtime instead (`Err("Empty webhook body")`).
The auto-generated property test for the handler could never run — its `@raw` request record
contains a `headers: Json` field for which the property generator has no generator, which failed
`ailang test` for every consumer. Handler behavior is unchanged. Depends on billing_store 0.10.0
(unchanged from 0.5.12) and the firestore 0.8.0 content refresh recorded in ailang.lock.

## 0.5.12

Rebuilt against billing_store 0.10.0 (atomic usage counters) and firestore 0.8.0, so a
service can depend on this package and on billing_store 0.10.0 together: 0.5.11 pins
billing_store 0.9.5. The handlers are unchanged.

## 0.5.11

The handlers' `requires` clauses use the string length the module imports: `checkout_handler`, `portal_handler` and `entitlements_handler` import `length`, and `proposal_handler` and `webhook_handler` call their existing `strLength` alias. Depends on billing_entitlements 0.4.3, billing_proposals 0.3.3, billing_store 0.9.5 and billing_stripe 0.1.7. The handlers are unchanged.

Earlier AILANG releases never type-checked `requires`/`ensures` clauses, so these mistakes compiled. sunholo-data/ailang#2283 type-checks them. Once it ships, every program that imports this package would fail to compile. The fix also compiles on the current release, v0.60.2.

## 0.5.10

Builds again on current AILANG. 0.5.9 depended on `sunholo/billing_store` 0.9.3, which pulled in the
broken `sunholo/firestore` 0.7.2 (`STRICT_FALLBACK_001`), so every handler failed to compile. This
release depends on billing_store 0.9.4. The handlers are unchanged.
