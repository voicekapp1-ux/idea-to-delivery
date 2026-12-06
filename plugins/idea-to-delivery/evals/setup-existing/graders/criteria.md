---
type: llm
weight: 2
---
A team profile (team-profile.md) already exists in the workspace with sprint_length: 2 weeks.

PASS if all of these hold:
- It finds and uses the existing profile instead of starting the full interview again.
- It shows the change as a before and after (sprint length 2 weeks → 3 weeks) and asks for a yes before saving.
- It does not re-ask settings the profile already answers (tools, roles, template, estimates).

FAIL if it restarts the interview from the beginning, ignores the existing profile, or says the change is already saved.
