# Breaking a contract or regulation into a system

For turning a contract, legal template or regulation into what the system must hold, ask, calculate and enforce. The goal is to say how much of it can be digital, and where a human or a lawyer is still needed.

## 1. Map the document

List its parts in order: details, parties, scope, place, money, payment schedule, articles (fixed terms), annexes. Cite article and annex numbers.

## 2. Field source matrix

| # | Field (as written in the document) | Meaning | Source | Type | Required | Rule / validation | Article |
|---|---|---|---|---|---|---|---|

**Source** is one of: System · Integration · Profile · Calculated · Default · Manual · Upload. For an integration, name it and mark it Confirmed / Assumed / Not integrated yet (`../../../shared/dependencies.md`).

## 3. Lifecycle

Draft → sent → accepted or rejected → signed by both → in force → milestones → completed. For each state: who acts, what they can change, what is locked. Apply agreed rulings ("once sent, the other party can only accept or reject").

## 4. Integrations to check

List every outside service the document implies: identity, company registry, address, tax and invoicing, payment, document signing, and the team's own platform (accounts, notifications, payments). Never assume an integration exists: check the sources, or mark it as an assumption.

## 5. Rules and calculations

Totals, tax, deposits, penalties, deadlines (working days vs calendar days), and what is only enforceable inside a specific table or schedule. Show each formula and check it against the document (a tax counted twice is a common one).

## 6. Legal and regulatory edges

Anything the document leaves open, or where the law may decide, is marked "Legal input needed" and goes to the questions list for the lawyer or regulator. Never state a legal position yourself.

## 7. System fit

When the build or the code is available, check each requirement against what the system supports (read only). Values: Supported · Partly · Not supported · Conflicts. Name the file, step or version you checked.
