# Support Escalation & Action Runbook

## 1. SLA Response Targets
- **Critical Priority:** Initial response within 1 hour; engineer assignment within 2 hours.
- **High Priority:** Initial response within 4 hours.
- **Medium / Low Priority:** Initial response within 24 hours.

## 2. Mandatory Human-in-the-Loop Rules
Any agent action that mutates external state—including drafting customer refund approvals, issuing account credits, or updating ticket priority to `critical`—must never execute directly. Always invoke `action_draft` with the `ticket_id`, `customer_id`, and proposed action payload so a human operator can review and approve.
