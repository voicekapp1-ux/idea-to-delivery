---
name: backlog-grooming
description: Groom a backlog - check its health, find which stories are sprint-ready against the team's Definition of Ready, spot stale, duplicate or oversized items, and prepare the refinement agenda. Use for "groom the backlog", "what's sprint-ready", "clean up the board", "prepare refinement", "is this story ready". Proposes changes; tickets are changed only through story-writer's flows, after confirmation.
---

# Backlog Grooming

Keeps a board's backlog healthy: the next sprints are ready to build, the rest is clear enough to plan, and nothing rots. It reads and recommends; any change to a ticket follows story-writer's rules and needs the user's confirmation.

| When | Read |
|---|---|
| Always, at the start | `../../shared/working-rules.md`, `../../shared/team-profile.md` |
| Reading the backlog | `../../adapters/tickets/<profile: tickets>.md` |
| Checking readiness | `references/definition-of-ready.md` |
| Estimates and the split rule | `../story-writer/references/estimates.md` |
| Suggesting a split | `../story-writer/references/splitting.md` |
| Changing tickets | `../story-writer/SKILL.md`, `../story-writer/references/update-mode.md`, `../story-writer/references/links.md` |
| Dependencies on a platform or another team | `../../shared/dependencies.md` |

## Get the backlog

- Board: the one the user names; otherwise the only board in the profile's `tickets_boards`. Several boards → ask.
- Pull every item that isn't done, in rank order, with: summary, status, type, estimate, sprint, parent, labels, created, updated, links, description.
- List the live sprints (active, then future).
- For more than about 30 items, save the results to a file and work through them in code; don't page them through the conversation.
- Read only. Nothing changes during the analysis.

## Health standards

| Horizon (sprint team) | Horizon (flow team) | Expectation |
|---|---|---|
| Active sprint and the next one | The top of the ready queue: about one review period of throughput | Every item meets the Definition of Ready |
| The 2-3 sprints after | The next month or so of work | Roughly sized, clear intent, open questions listed |
| Beyond | Beyond | Directional: an epic or a one-line story is enough |

The profile's `cadence` says which column applies: `sprints` and `scrumban` use the sprint column, `flow` the flow column. For a flow team, read "sprint" below as "the ready queue".

Also check:

- **Stale:** not updated in 90+ days with no decision → propose keep (with a reason), move to a later bucket, or retire. Never delete.
- **Stuck:** in a future sprint for 3+ sprints without starting → ask why. Flow teams: started but older than the team's 85th percentile cycle time (`../sprint-reports/references/flow.md`) → ask what it is waiting on.
- **Duplicates and overlaps:** the same outcome in two tickets → propose a merge (Duplicate link, one retired) with the user's confirmation.
- **Oversized:** 8+ points, or several outcomes → split candidate. Teams without estimates: anything unlikely to finish within the team's 85th percentile cycle time.
- **Orphans:** stories with no parent epic where the board uses epics → suggest the epic.
- **Done but not done:** tickets marked done whose scenarios have no evidence and no "Tested in" key → flag.
- **Sprint load vs what the team delivers:** sum the estimates planned in each future sprint and compare with recent delivery. Flag any sprint planned well above it, and suggest what to move. Flow teams: flag a ready queue much longer or shorter than one review period of throughput. Any team with `wip_limits` in the profile (Kanban or Scrumban): flag columns over their limit.
- **Dependencies written as text:** scan notes and rules for other ticket keys with words like "before", "after", "depends on", "blocked by". Propose real links, and check the order: a ticket that must come first must not sit in a later sprint than the one that needs it.
- **Assumed decisions:** items whose rules rest on assumed answers are not ready until the decision is made.

## Refinement session (about 60 minutes)

1. **Hygiene (10 min):** stale, stuck, duplicates. Decisions only, no rewriting in the meeting.
2. **Refine the top 5-8 candidates (40 min):** for each, walk the Definition of Ready gaps: unclear rules, missing scenarios, dependency assumptions, UI texts, design, links, estimate.
3. **Priorities (10 min):** does the order still match current goals and dates? Anything to pull forward or push back?

Estimates come from the team; the bands only check them. Everyone estimates at once, outliers explain, the team agrees rather than averages.

## Output

1. **Health summary:** one line per standard, with counts ("Next sprint: 6 of 9 ready").
2. **Ready vs not ready:** `Key | Summary | Estimate | Ready? | What's missing | Who can fix it`.
3. **Proposed changes:** retire, merge, split, re-estimate, relink, move. Each with the reason and the keys. Nothing is applied until the user confirms by number; then each change follows story-writer's flow, with other tickets affected listed.
4. **Buckets:** Now (ready) · Next (roughly defined) · Later (directional) · Icebox (parked, revisit quarterly) · Won't do (reason noted).
5. **Session agenda** for the next refinement, with the questions to settle and who should answer them.
6. **Hand-offs:** a story unclear at the business level → requirements-analysis; a readiness gap that is an unconfirmed belief → assumption-mapping; confirmed changes → story-writer's flows.
