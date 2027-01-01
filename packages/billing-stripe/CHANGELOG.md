# Changelog

## 0.1.10

`mapEventToStateChange` fills in `currentPeriodStart`, `currentPeriodEnd` and `cancelAtPeriodEnd` from the numbers and booleans Stripe sends. They were always empty or `false`. Period dates are read from the subscription item when newer API versions put them there.

## 0.1.9

`verifyWebhookAt(signatureHeader, rawBody, nowSeconds)` also checks that the event was signed within five minutes. Services should call it in place of `verifyWebhook`, which is unchanged.

## 0.1.8

Checkout, portal and customer requests are built with `urlEncodeForm`, so URLs with a query string and emails with `+` reach Stripe unchanged. Signatures are the same.

## 0.1.7

`stripe_event_mapper.ail` imports `length` from `std/string` for the contract of `jsonStr`. The adapter code is unchanged.

Earlier AILANG releases never type-checked `requires`/`ensures` clauses, so these mistakes compiled. sunholo-data/ailang#2283 type-checks them. Once it ships, every program that imports this package would fail to compile. The fix also compiles on the current release, v0.60.2.
