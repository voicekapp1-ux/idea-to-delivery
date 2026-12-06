# Requirements specification and traceability

For teams that need more than story candidates: an approved list of requirements that someone outside the team (an auditor, a regulator, a client, a test lead) can check, and a matrix proving each one was built and tested. Regulated work (banking, health, government, anything under a contract) usually needs this.

Write it **after** the gap analysis, from agreed findings only. A requirement is never written from an open case: open cases stay as questions until someone rules on them.

## IDs

| Item | ID | Example |
|---|---|---|
| Use case | `UC-01` | UC-03 Merchant refunds part of a payment |
| Functional requirement | `FR-001` | FR-014 The total of all refunds on a payment never exceeds the captured amount |
| Non-functional requirement | `NFR-001` | NFR-004 A refund request completes within 5 s for 95% of requests |

- IDs are never reused and never renumbered. A changed requirement keeps its ID and gets a new version; one that is replaced is retired with "replaced by FR-031". Nothing is deleted.
- If the team already numbers requirements another way, follow its scheme (the profile's `decision_log` shows the habit).

## Use cases

One per goal an actor reaches through the system. Actors are the profile's `roles`, plus external systems.

```
UC-03 Merchant refunds part of a payment
Primary actor: Merchant · Other actors: Card network (external)
Preconditions: the payment is captured; the merchant is signed in
Trigger: the merchant chooses Refund on the payment detail page
Main flow:
  1. The system shows the amount still refundable.
  2. The merchant enters an amount and confirms.
  3. The system checks FR-014 and sends the refund to the original card (FR-016).
  4. The system records the refund and emails the customer (FR-018).
Alternative and exception flows:
  2a. The amount is more than what is refundable → the system refuses it (FR-014).
  3a. The card network declines → TBD (OQ-04)
Postconditions: the refund is recorded; the refundable amount is reduced
Requirements: FR-014, FR-016, FR-018 · NFR-004
Source: Partial refunds spec v0.3 (2.1, 2.2, 2.4) · Decisions: AD-02
```

Every step that holds a rule points to the requirement that states it. An exception flow nobody has decided stays `TBD` with its open question.

## Functional requirements

`ID | Requirement | Use case | Priority | Source | Status | Version`

- **One testable statement each.** "The system shall…" or plain present tense, one behaviour, with a measure where one applies. The quality checks for acceptance criteria apply (no "fast", "user-friendly", "properly").
- **Priority:** Must · Should · Could · Won't (this release). Ask the product owner; never assign Must yourself.
- **Source:** the clause, section, decision or person it comes from, as `../../../shared/sources-and-decisions.md` says. A requirement with no source is a proposal, and its status says so.
- **Status:** Proposed · Agreed · Changed (with the version) · Retired (with the replacement).

## Non-functional requirements

Same table, grouped by category. Walk every category and write "none stated" rather than skipping one; a silent gap is the usual reason an NFR is missed.

| Category | Typical questions |
|---|---|
| Performance | Response time under what load, at which percentile |
| Availability and recovery | Uptime, maintenance windows, how much data may be lost, how fast it comes back |
| Security | Who may do what, authentication strength, what is logged |
| Privacy and data | Personal data held, retention, deletion on request, where it is stored |
| Audit | What must be provable later, and to whom |
| Accessibility | The standard and level (e.g. WCAG 2.2 AA) |
| Localisation | Languages, right-to-left, formats for dates, numbers and currency |
| Compatibility | Browsers, devices, app versions, integrations |
| Compliance | Each regulation or contract clause, cited |

Numbers in NFRs (5 s, 99.9%, 7 years) come from a source or a person. Unknown → `TBD`, listed as an open question for the owner in the profile's `escalate`.

## Traceability matrix

`Requirement | Source | Use case | Story | Test cases | Status`

| Requirement | Source | Use case | Story | Test cases | Status |
|---|---|---|---|---|---|
| FR-014 | Spec 2.1, AD-02 | UC-03 | ACM-512 | C2, C5 | Built, tested |
| FR-016 | Spec 2.4 | UC-03 | ACM-512 | C3 | Built, not tested |
| FR-018 | Spec 2.3 | UC-03 | — | — | **No story** |

How the links are made:

- **Requirement → story:** story-writer writes `Implements: FR-014, FR-016` in the ticket's Source line. Building the matrix means searching the tracker for those IDs (through the ticket adapter), not remembering them.
- **Story → test cases:** test-cases traces each case to the story's criteria; a case proving a requirement directly names it in its step, as `(FR-014)`, the same way scenarios are named `(S3)`.
- **Status** comes from the tracker and the test results the user gives, never from assumption. "Tested" means a test result exists, not that cases were written.

### What the matrix must flag

| Gap | Why it matters |
|---|---|
| A requirement with no story | It will not be built |
| A story that implements no requirement | Work nobody asked for, or a requirement missing from the spec |
| A requirement with no test case | It cannot be shown to work |
| A test case that traces to nothing | Testing something nobody asked for, or a lost link |
| A retired requirement still linked to an open story | The story builds something no longer wanted |
| A requirement changed after its story was written | The story and its cases may be out of date |

Report the counts first ("42 requirements: 37 with a story, 31 tested, 5 with no story"), then each gap with its IDs.

## Where it lives

- In the docs tool, through page-writer: a hub page **Requirements specification** with child pages Use cases · Functional requirements · Non-functional requirements · Traceability matrix. Drafts first; approved only on the user's word.
- Without a docs tool: one markdown file, plus the matrix as a CSV (`Requirement,Source,Use case,Story,Test cases,Status`) for a spreadsheet.
- The matrix is rebuilt from the tracker each time it is asked for, so it is never more out of date than the last check. Put the check date on it.

## Quality check before delivering

- Every requirement has a source, or is marked Proposed.
- Every use case step that holds a rule names its requirement; every requirement belongs to a use case or says why not (most NFRs).
- Every NFR category is covered or says "none stated".
- No requirement was written from an open case.
- The matrix counts match its rows.
