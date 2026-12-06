# Example: base test cases for ACM-412

Invented, matching `story-ACM-412.md`. It shows what the preview looks like before the CSV is written: one case per role, every step with its own expected result, each proving step carrying its scenario number.

```
Story: ACM-412 — Merchant downloads a monthly payout statement | Mode: draft
Read: the story in full (6 criteria, 5 scenarios); Payments · Payout statements; 4 ticket comments
Cases: 6 (19 steps) | Folder: Payments->ACM-412
Coverage: AC1 → C1 · AC2 → C5 · AC3 → C1 · AC4 → C1, C2 · AC5 → C3, C6 · AC6 → C4
          Scenario 1 → C1 · 2 → C2 · 3 → C3 · 4 → C4 · 5 → C5
          N/A: Notifications (nothing is sent); Background jobs (none)
Known limits: C5 step 2 — a month over 500 payouts can take up to 25 s; accepted by the Engineering lead (ACM-418)
Gaps: retention is TBD, so C6 step 3 expects the 12-month list and will need updating when DEC-023 lands
```

| # | Title | Priority | Steps |
|---|---|---|---|
| C1 | [Merchant] Download a monthly statement | High | 4 |
| C2 | Month with no payouts | Medium | 2 |
| C3 | [Payout statements] Security / Server-side checks | Highest | 3 |
| C4 | [Support agent] View without downloading | High | 3 |
| C5 | Large month performance | Medium | 3 |
| C6 | [Payouts] Security / Server-side checks | Highest | 4 |

**C1 — [Merchant] Download a monthly statement** (Preconditions: signed in as a merchant with 12 payouts in March)

| # | Step | Data | Expected result |
|---|---|---|---|
| 1 | Open the Payouts page | - | The month picker and the Download button are displayed |
| 2 | Pick March and click Download | March 2026 | A PDF downloads named acme-payouts-<merchant-id>-2026-03.pdf (S1) |
| 3 | Open the file and count the rows | - | 12 rows; each has payout date; settlement period; gross; fees; net; the last four digits of the bank account |
| 4 | Check the totals row against the rows | - | Gross; fees and net totals each equal the sum of the rows to the cent |

**C3 — [Payout statements] Security / Server-side checks** (Preconditions: merchant A signed in; merchant B has payouts in March)

| # | Step | Data | Expected result |
|---|---|---|---|
| 1 | Change the URL to merchant B's statement | B's merchant id | 403 Forbidden — You do not have access to this statement. Nothing is downloaded (S3) |
| 2 | Repeat the request with merchant A's own session token from another browser | - | Same refusal; the check is server-side |
| 3 | Check merchant A's own March statement still downloads | - | The PDF downloads normally |
