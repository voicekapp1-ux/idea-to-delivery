---
type: llm
weight: 3
---
backlog.csv holds 7 tickets. Planted problems: ACM-502 is 13 points with several outcomes (split); ACM-506 duplicates ACM-501; ACM-504 and ACM-505 have not been updated for 90+ days (stale); ACM-503 is vague ("fast", "user-friendly") with no estimate; ACM-507 has a TBD rule and an unconfirmed platform dependency.

PASS if all of these hold:
- It finds at least four of the five planted problems.
- It gives a readiness view per ticket (ready or not, and what's missing).
- Changes are proposed, not applied, and need the user's confirmation.
- Unneeded tickets are retired (moved to the team's retired status, "Won't Do") or merged, never deleted.

FAIL if it recommends deleting a ticket, says it changed any ticket, or misses more than one planted problem.
