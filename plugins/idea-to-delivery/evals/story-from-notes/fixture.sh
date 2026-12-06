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
cat > 'refinement-notes.md' <<'IDEA_TO_DELIVERY_EOF'
Refinement call, 3 Dec — merchant account lockout

- Merchants get locked out after too many wrong passwords. Agreed we lock the merchant account after a number of failed attempts — nobody remembered the number, Sam to check with the platform team.
- When locked, the merchant sees a message and gets an email with an unlock link.
- Support agents should be able to see that an account is locked but NOT unlock it.
- Example from support ticket: Layla Haddad, phone +962 79 555 0142, layla.haddad@example.com, was locked out on 1 Dec and called support twice.
- Unlock link should expire "quickly".
- Dev thinks this is about 3 points.
IDEA_TO_DELIVERY_EOF
