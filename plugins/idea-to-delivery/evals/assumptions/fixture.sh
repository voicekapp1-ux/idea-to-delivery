#!/usr/bin/env bash
# Writes this case's input files into the run's empty workspace. Runs only with --scaffold.
set -e
cat > 'team-profile.md' <<'IDEA_TO_DELIVERY_EOF'
# Team profile: Acme Payments (eval fixture)

An invented team for the eval suite. No ticket or docs tool is connected, so every job uses the export fallback.

```yaml
team: Acme Payments
tickets: export
tickets_project: ACM
tickets_boards:
  - Payments: label `payments`
docs: export
docs_space: PAY
sources:
  - email: not connected yet (pasted by hand)
diagrams: mermaid
tests: csv
tests_quoting: strict
tests_folder: Payments->ACM-412
qa_ticket: none
template: default-8
estimates: points+time
estimate_bands: default
retired_status: Won't Do
definition_of_ready: built-in
source_tags: [Contract], [Legal], [Docs], [Decided n]
page_style: built-in
spec_language: English
ui_language: same
roles:
  - Admin: Acme staff running the platform
  - Merchant: a business that takes payments through Acme
  - Customer: the person paying a merchant
  - Support agent: read-only support sessions
glossary:
  - Payout: the transfer of settled funds to a merchant's bank account (not: refund)
  - Settlement: the batch that closes a day's transactions (not: payout)
platform: Acme Core (sign-in, accounts, notifications, audit log)
escalate:
  platform: Platform lead
  legal: Legal team
  technical: Engineering lead
decision_log: "Payments · Decisions" page, numbered DEC-001
owner: A. Rivera (product owner)
cadence: sprints
sprint_length: 2 weeks
team_shape: 2 developers, 1 QA
jobs: [analysis, assumptions, pages, diagrams, tickets, test-cases, grooming, delivery-reports]
```
IDEA_TO_DELIVERY_EOF
cat > 'refund-spec.md' <<'IDEA_TO_DELIVERY_EOF'
# Partial refunds — spec v0.3

## 1. Purpose
Let a Merchant refund part of a payment to the Customer instead of the full amount.

## 2. Rules
2.1 A Merchant can refund any amount up to the original payment amount.
2.2 A payment can be partly refunded more than once.
2.3 The Customer gets an email when a refund is made.
2.4 Refunds go back to the original card.

## 3. Screens
3.1 The payment detail page gets a "Refund" button that opens an amount field.

## 4. Out of scope
Refunds to a different card or to a bank account.
IDEA_TO_DELIVERY_EOF
