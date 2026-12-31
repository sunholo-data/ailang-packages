# sunholo/billing_proposals

Prepare a plan change for human approval and track its status. The package is pure (`max = []`), so your application saves proposals and creates checkout sessions.

From an AILANG project beside the `ailang-packages` checkout, run

```bash
ailang add --path ../ailang-packages/packages/billing-proposals
ailang lock
```

A new proposal starts in `PendingApproval`, the only state in which you can create an approval link.

```ailang
import pkg/sunholo/billing_proposals/proposal (Agent, createProposal, canCreateApprovalLink)

export pure func ready() -> bool =
  let proposal = createProposal(
    "prop_7", "user_42", "pro_monthly", "Monthly quota reached",
    Agent("assistant"), "2026-03-23T12:00:00Z"
  )
  in canCreateApprovalLink(proposal)
```

After checkout setup, call `markAwaitingPayment` with the proposal, URL and expiry. The `proposal` module also handles approval, expiry and rejection. Use `proposal_summary` to explain the change to the customer.

See [AGENT.md](AGENT.md) for the lifecycle and function signatures.
