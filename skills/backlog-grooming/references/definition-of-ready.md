# Definition of Ready

A story is ready for a sprint (or, for a flow team, ready to be pulled) when every line below is true, or the gap is explicitly accepted by the user. Noting it on the ticket is a proposed change, made through story-writer after confirmation. A team with its own Definition of Ready records it in the profile, and that one wins.

| # | Check | How to verify |
|---|---|---|
| 1 | Every section of the team's template is present | The headings in the description (`../../story-writer/references/template.md`) |
| 2 | The user story has a specific role, a goal and a real benefit | Roles from the profile |
| 3 | Acceptance criteria are testable | No vague words without a measure |
| 4 | Test scenarios cover every criterion, with at least one negative case | Numbered; "Tested in" items name a key |
| 5 | No open TBD in the business rules, and no rule resting on an assumed decision | TBDs elsewhere are listed and accepted |
| 6 | Dependencies are Confirmed, or Assumed with someone named to confirm them before the sprint | The dependencies block |
| 7 | UI texts present, or the missing ones listed as TBD | The texts table, when 3 or more |
| 8 | Design available for UI work, or "no design needed" stated | The design section |
| 9 | Estimated, consistent with the bands, and 5 points or less. Teams without estimates: right-sized instead | `../../story-writer/references/estimates.md` |
| 10 | Dependencies linked, and blockers done or planned earlier | The ticket's links |
| 11 | Source cited, and the ticket agrees with it | The `Source:` line |
| 12 | "Done when" line present | The last line of the notes |

Report readiness as `Ready` · `Ready with accepted gaps` · `Not ready (n checks failing)`, listing the failing check numbers.

**Format updates vs readiness gaps.** When the team adds a check to its template, tickets written before that date are missing it through age, not through sloppiness. Report those as **"Format update"**, separately from real readiness gaps, so nobody is asked to rewrite history before a sprint.

Bugs: checks 1, 3, 4 (reproduction steps instead of scenarios), 9 and 10 apply. Tasks: 1, 5, 9, 10.
