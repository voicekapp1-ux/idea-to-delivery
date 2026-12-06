# Estimates

The profile's `estimates` says what the team uses: `points+time`, `points`, `sizes` or `none`. With `none`, leave the fields empty and use only "Right-sizing" below.

## Right-sizing (teams without estimates)

Many flow teams don't estimate; they keep items small enough that counting them works. The check instead of a band: **could this finish within the team's usual cycle time** (the 85th percentile, from `../../sprint-reports/references/flow.md`, or the team's own rule such as "under a week")? If not, or if it holds several outcomes, suggest a split (`splitting.md`). Never add an estimate field the team doesn't use.

## The default bands

Teams start here and adjust. **Use the profile's `estimate_bands` when it sets the team's own**; otherwise these defaults. When a team changes a band, offer to record it in the profile, with the user's yes.

| Points | Complexity | Focus hours | Timeframe | Example |
|---|---|---|---|---|
| 1 | Trivial | 1-4h | Less than half a day | Change a page's text; update an error message |
| 2 | Low | 4-8h | About 1 day | Add a form field; one simple isolated UI control |
| 3 | Medium | 8-16h | 1.5-2 days | A standard backend endpoint; styling a multi-step form |
| 5 | High | 16-32h | 3-4 days | A third-party payment gateway; complex data filtering |
| 8 | Critical | 32-40h+ | A week or more | Redesigning a whole dashboard; should be split |

T-shirt sizes map to the same rows: XS=1, S=2, M=3, L=5, XL=8.

## Rules

- **Suggesting:** when the user doesn't know, compare the scope to the examples and pick the closest band. Suggest points and a time inside that band, in hours. Label both "suggested", with the band name.
- **Only points given, and the team uses `points+time`:** suggest a time inside that band. A team on `points` alone gets no time. **Time only:** suggest the band that contains it.
- **Consistency check:** convert time to hours (1d = 8h, 1w = 40h). If it falls outside the band for the given points, keep the user's values and flag it under Gaps, e.g. "3 points usually means 8-16h; you gave 3d (24h), which fits 5." Bands share their edges, so a value on a boundary is fine.
- **Non-standard points:** keep them, flag them.
- **Too big:** at 8 points, or over about 40h, add to Gaps: "This is 8+ points; the usual rule is to split it." Offer a split (`splitting.md`). Still create it as one ticket if the user confirms.
- The user's confirmed values always win. The bands only drive suggestions and warnings.

## Estimate fields the team doesn't use

Many trackers carry per-layer fields (frontend, backend, QA estimates). Leave them empty unless the user says the team plans with them (ask when it matters, never assume): developers usually track their own layers in their own sub-tasks. Never create sub-tasks unless the user asks for them.
