# Team profile: Acme Payments (example)

An invented team, filled in so you can see what a finished profile looks like. Delete it once you have your own.

```yaml
team: Acme Payments

tickets: jira
tickets_project: ACM
tickets_boards:
  - Payments: label `payments`
  - Platform: Team field (resolved live)
docs: confluence
docs_space: PAY
sources:
  - google drive: connected
  - email: connected
  - slack: not connected yet (requirements pasted by hand until then)
diagrams: drawio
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
