# ACM-507 — Lock a merchant account after failed sign-ins

Invented, for the invented team in `team-profile.md`. An agreed story with one rule still open, written from the refinement on 3 December (`refinement-notes.md`). Try it with "Write the test cases for ACM-507".

---

**📖 Full Description / User Story:**

As a Merchant, I want my account to lock after repeated wrong passwords, so that someone guessing my password can't get into my payouts.

**🏢 Business Rules:**

- After `TBD` failed sign-in attempts in a row, the merchant account is locked (see Gaps).
- A locked merchant sees the message «Your account is locked. Check your email to unlock it.» (T1) and cannot sign in.
- When the account locks, the merchant gets an email with an unlock link.
- The unlock link works once and expires after 30 minutes (DEC-031).
- A successful sign-in resets the count of failed attempts.
- A Support agent can see that an account is locked, but cannot unlock it.

**⚒️ Impacted Areas:**

- Merchant portal → Sign-in
- Acme Core → sign-in, accounts, notifications

**🤝 Acceptance Criteria:**

- The account locks on the failed attempt that reaches the limit, and not before.
- While locked, every sign-in attempt shows T1, even with the right password.
- The unlock email arrives, and its link unlocks the account once.
- An unlock link older than 30 minutes, or used before, does not unlock the account.
- A Support agent sees a "Locked" badge on the merchant, with no unlock control.

**🧪 QA Testing Scenarios:**

- **Scenario 1 – Lock at the limit:** Given a merchant with the right password, when they enter a wrong password until the limit is reached, then the account locks and T1 is shown.
- **Scenario 2 – Right password while locked (negative):** Given a locked account, when the merchant enters the right password, then T1 is shown and they are not signed in.
- **Scenario 3 – Unlock by email:** Given a locked account, when the merchant opens the unlock link within 30 minutes, then the account unlocks and they can sign in.
- **Scenario 4 – Expired or used link (negative):** Given an unlock link that is older than 30 minutes, or already used, when the merchant opens it, then the account stays locked.
- **Scenario 5 – Support agent (negative):** Given a Support agent viewing a locked merchant, when they open the merchant's page, then a "Locked" badge is shown and no unlock control is displayed.

**⚙️ Technical Specifications:**

- **Depends on Acme Core:**
  - Counting failed attempts and locking: Assumed, not confirmed with the Platform lead
  - Sending the unlock email: Assumed, not confirmed with the Platform lead

**🎨 Design / UI Mock-Up (Concept):**

- T1 appears in the existing sign-in error strip.
- The "Locked" badge uses the existing status badge on the Support agent's merchant page.

| ID | Where | UI element | Text (UI) | Meaning |
|---|---|---|---|---|
| T1 | Sign-in page | Error strip | Your account is locked. Check your email to unlock it. | — |

**📙 Notes:**

- Source: refinement, 3 Dec (`refinement-notes.md`) · Decisions: DEC-031
- Gap: the number of failed attempts before a lock is `TBD`. Sam is checking it with the Platform lead.
- **Done when:** every scenario has QA evidence, or is marked ➜ Tested in a linked ticket.
