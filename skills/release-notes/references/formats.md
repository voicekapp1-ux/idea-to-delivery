# The two texts

Written separately: the customer notes are never a trimmed copy of the stakeholder update. Both come only from items under "In this release" (and, for the update, the other two tables).

## Customer notes

### Layout

```
# What's new: <product or area> · <release date | TBD>

## New
- <What the user can now do, in one sentence.>

## Improved
- <What works better, and where.>

## Fixed
- <What no longer goes wrong, and where.>

<Known issue, only if the user agrees to publish it.>
```

- **New:** something users could not do before. **Improved:** a change to something that already existed. **Fixed:** a defect removed. Decide by what changed for the user, not by issue type alone (a "Story" can be a fix); ask when unclear.
- Leave out empty sections. Internal-only work (refactoring, tooling, tech debt, test work) is not in the notes; it shows as "internal only" in the preview mapping.
- One line per change users would notice. Several tickets for one change make one line; the mapping lists every key behind it.
- More than about 10 lines → group under areas of the product (headings), not one long list.

### Writing the line

| Do | Not |
|---|---|
| Say what the user can do or sees, from their side: "Merchants can download a payout statement as a PDF from the Payouts page." | Ticket wording: "Implement PDF export endpoint for payout statements (ACM-431)" |
| Use the role names in the profile's `roles` | "users" when the change is only for some roles |
| Quote the UI text exactly: the «Download statement» button | A translated or tidied label |
| Name a benefit only when a ticket or the user states it | "making month-end faster" with no source |
| Fixes: "Refund amounts now show the correct currency on receipts." | Cause, stack trace, internal service names |
| Security: "We fixed a security issue in sign-in." | How it worked, who could exploit it, the endpoint |

## Stakeholder update

### Layout

```
<Release or sprint> · <release date | TBD> · Goal: <goal | TBD>

<One-line verdict: what shipped against the goal, e.g. "Payout statements and refunds in the merchant app shipped; bulk refunds slipped to the next release.">

Shipped
| Key | What shipped | Goal it serves |

Slipped, and why
| Key | What | Why (with evidence) | Now planned for |

Risks
- <Risk, the ticket or comment it comes from, who owns it>

Known issues
| Key | Issue | Affects | Workaround | Status |

Security: <items flagged for <owner from escalate>, wording held | none>
Open: <TBDs and questions still with the user>
```

- **Why** comes from ticket comments or status history, cited by key ("blocked on the platform team since 12 May, per ACM-440 comments"). No evidence → "reason not recorded".
- **Now planned for** only when the ticket shows it (sprint, fix version) or the user says so; otherwise `TBD`.
- **Known issues** are open bugs linked to shipped items, or ones the user names. Show what the tracker holds; don't rate severity yourself.
- Item counts are fine here. Points, say / do and sprint statistics belong to sprint-reports: offer the handoff, don't compute them inline.
- Keep it to one screen. Readers want the verdict, what slipped, and what could hurt them.
