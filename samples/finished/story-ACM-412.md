# Example: a finished ticket

Invented, for the invented team in `../team-profile.md`. It shows the `default-8` template filled in properly: one outcome, testable criteria, numbered scenarios, dependencies marked, a cited source.

---

**Preview that was approved**

```
Path: full
Project: ACM | Type: Story | Summary: Merchant downloads a monthly payout statement
Board(s): Payments → label payments
Sprint: Sprint 34
Estimate: 3 (Medium) | 12h
Priority: Medium | Assignee: unassigned | Parent: ACM-380 (Payout visibility)
Links: blocks ACM-418 · relates to ACM-399 | Web link: Payments · Payout statements
Other tickets affected: ACM-418 (gains a Blocks link from this ticket)
Gaps / drafts: retention period TBD (how far back statements go); Scenario 5 drafted
Quality notes: "quickly" in the original note replaced with a measurable criterion: 10 s for up to 500 payouts, agreed by A. Rivera (product owner) in refinement on 4 Nov
Masked: one merchant name and bank account in the pasted support ticket
```

---

**📖 Full Description / User Story:**

As a Merchant, I want to download a statement of my payouts for a chosen month, so that I can reconcile what Acme sent me against my own books without contacting support.

Merchants currently ask support for this by email, around 40 times a month.

**🏢 Business Rules:**

- A statement covers one calendar month, in the merchant's own time zone.
- It lists every payout with: payout date, settlement period covered, gross amount, fees, net amount, and the bank account's last four digits.
- Totals at the bottom must equal the sum of the rows.
- Only a merchant's own statements are available to them. A Support agent can view but not download.
- A month with no payouts produces a statement with zero rows and a zero total, not an error.
- How far back statements are available is `TBD` (see Gaps).

**⚒️ Impacted Areas:**

- Merchant portal → Payouts
- Statement service (new endpoint)
- Acme Core → accounts and permissions

**🤝 Acceptance Criteria:**

- A merchant can pick any month from a list and download it as a PDF.
- The file is generated and the download begins within 10 seconds for a month with up to 500 payouts.
- The file name is `acme-payouts-<merchant-id>-<YYYY-MM>.pdf`.
- The totals row equals the sum of the rows, to the cent.
- A merchant cannot download another merchant's statement, including by changing the URL.
- A Support agent sees the statement on screen with the download control disabled.

**🧪 QA Testing Scenarios:**

- **Scenario 1 – Download a normal month:** Given a merchant with 12 payouts in March, when they pick March and click Download, then a PDF with 12 rows and matching totals is downloaded.
- **Scenario 2 – Empty month:** Given a merchant with no payouts in April, when they pick April, then a statement with zero rows and a zero total is downloaded.
- **Scenario 3 – Another merchant's statement (negative):** Given merchant A is signed in, when they request merchant B's statement by changing the URL, then the request is refused with 403 and nothing is downloaded.
- **Scenario 4 – Support agent (negative):** Given a Support agent is viewing a merchant, when they open the statement, then it is shown on screen and the download control is disabled.
- **Scenario 5 – Large month (draft):** Given a merchant with 500 payouts, when they download the month, then the download begins within 10 seconds.

**⚙️ Technical Specifications:**

- New endpoint `GET /merchants/{id}/statements/{yyyy-mm}` returning `application/pdf`.
- Permission checked server-side on every request, not only in the portal.
- **Depends on Acme Core:**
  - Merchant identity and permissions: Confirmed (ACM-301)
  - Time zone stored on the merchant profile: Assumed, not confirmed with the Platform lead

**🎨 Design / UI Mock-Up (Concept):**

- Payouts page: a month picker and a Download button above the payout list.
- No new components; uses the existing table and button styles.

**📙 Notes:**

- Source: Payments · Payout statements (Rules) · Decisions: DEC-022
- Gap: the retention period is not decided. DEC-023 is open with the Legal team; until it is settled, the month list shows the last 12 months.
- **Done when:** every scenario has QA evidence, or is marked ➜ Tested in a linked ticket.
