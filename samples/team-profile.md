# Team profile: Acme Payments (sample)

An invented team, set up so the samples work with nothing connected: every job uses the export fallback, so nothing is written anywhere but your folder, and only after you say yes.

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
  business: Product owner
  technical: Engineering lead
decision_log: "Payments · Decisions" page, numbered DEC-001
owner: A. Rivera (product owner)
cadence: sprints
sprint_length: 2 weeks
team_shape: 2 developers, 1 QA
jobs: [analysis, assumptions, pages, diagrams, tickets, test-cases, grooming, delivery-reports]
```
