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
cat > 'backlog.csv' <<'IDEA_TO_DELIVERY_EOF'
Key,Summary,Type,Status,Story points,Sprint,Parent,Created,Updated,Description
ACM-501,Merchant downloads payout statement as PDF,Story,To Do,3,Sprint 35,ACM-380,2026-10-20,2026-11-28,Has rules and scenarios; acceptance criteria testable
ACM-502,Payments revamp,Story,To Do,13,Sprint 35,,2026-10-01,2026-11-30,Rebuild the payment list page and the refund flow and the export and the filters
ACM-503,Make dashboard faster,Story,To Do,,Sprint 36,ACM-390,2026-09-12,2026-11-02,Dashboard should be fast and user-friendly
ACM-504,Support agent sees lockout status,Story,To Do,2,,ACM-395,2026-03-02,2026-04-10,Depends on ACM-507 being done first
ACM-505,Old CSV export for settlements,Story,To Do,5,,ACM-380,2025-12-01,2026-01-15,No activity since January
ACM-506,Merchant downloads payout statement in PDF format,Story,To Do,3,,ACM-380,2026-11-25,2026-11-25,Same as statement download
ACM-507,Lock merchant account after failed sign-ins,Story,To Do,3,Sprint 37,ACM-395,2026-11-01,2026-11-20,Attempt limit TBD with platform team
IDEA_TO_DELIVERY_EOF
