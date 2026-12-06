---
name: sprint-reports
description: Delivery reporting and planning from real tracker data, for sprint teams and Kanban (flow) teams - sprint reports (committed vs done, carry-over, scope change, quality), capacity planning for the next sprint, flow reports (throughput, cycle time, work in progress, aging items), forecasts of when work will be done, and retrospectives with tracked actions. Use for "sprint report", "how did the sprint go", "plan capacity for next sprint", "how much can we take", "flow report", "cycle time", "throughput", "when will these be done", "prepare the retro", "retro actions". Not for release notes or a stakeholder update on what shipped (release-notes).
---

# Sprint Reports

Reports on and plans the team's delivery using only real data from the tracker: sprints for a sprint team, flow measures for a Kanban team (the profile's `cadence`). Never invents a metric: every number comes from a query or a calculation the user can check.

| When | Read |
|---|---|
| Always, at the start | `../../shared/working-rules.md`, `../../shared/team-profile.md` |
| Reading the data | `../../adapters/tickets/<profile: tickets>.md` |
| Sprint report (`cadence: sprints` or `scrumban`) | `references/sprint-report.md` |
| Capacity planning (`cadence: sprints` or `scrumban`) | `references/capacity.md` |
| Flow report, forecast or replenishment (`cadence: flow`) | `references/flow.md` |
| Retrospective | `references/retro.md` |
| Points and hours | `../story-writer/references/estimates.md` |

## Team context (confirm each time; it changes)

Read it from the profile first: `team_shape`, `sprint_length` (or, for a flow team, `review_cadence` and `wip_limits`) and `estimates`. Then ask only what is different this time (leave, someone new, a changed sprint), and don't assume it from last time. A setting that is missing or turned out wrong is offered to the profile with a before → after and the user's yes.

**Sprints or flow.** Read the profile's `cadence`. A flow team has no sprint to report on: use `references/flow.md` for the report and for planning, and never ask it for a sprint length or a commitment. A Scrumban team (`cadence: scrumban`) gets the sprint report plus the work-in-progress and aging-items sections of `references/flow.md`. The retro works the same for both; a flow team holds it every review period.

## Getting the data

- Sprint teams: list the board's sprints (active, closed, future). Ask which one if it isn't obvious. Flow teams: the period to report on (default: the last 12 weeks).
- Pull the sprint's issues with: summary, status, type, estimate, assignee, created, resolved, labels, parent.
- Status history when timing matters: the issue changelog, oldest first.
- Save the data to a file and compute in code. Don't estimate figures in prose.
- Read only. Moving issues between sprints follows story-writer's rules and needs confirmation.

## Counting rules

These catch most of the wrong numbers in sprint reports:

- **Points live on the stories, tasks and bugs, not on sub-tasks.** Per-layer sub-tasks carry no points: never add them to the totals. Report sub-task progress separately as a signal ("QA sub-tasks: 4 of 12 done").
- **Retired is not done.** A retired or cancelled status often sits in the tracker's "Done" category. Report it apart from completed work, and take it out of the scope used for percentages.
- **A code-complete status is not done.** "Merged" and the like mean the code is finished and QA hasn't tested it. Report it as "merged, not yet tested".
- **Done here is not "shipped".** Completed counts what is in a done status at the sprint's end, done-but-unproven included (reported apart, as a signal). Release notes are stricter on purpose: unproven work isn't shipped there (`../release-notes/SKILL.md`). Say so if someone compares the two.
- **Scope at sprint start:** use the changelog where available. If you approximate it (by creation date, say), say so.

## Mid-sprint check (active sprint)

When the sprint is still running, report: days elapsed vs total, done vs active scope, items by status, the largest open items, items at risk (big and not started, blocked, waiting on another team), and what must happen this week to land the sprint goal. Never present a projection as a fact.

## Handoffs

| When | Hand to |
|---|---|
| The report or retro shows a recurring requirement problem | requirements-analysis or story-writer |
| The finished work should become release notes or a stakeholder update | release-notes |
| Capacity planning needs the ready list | backlog-grooming |
| Moving tickets into or between sprints, once confirmed | story-writer's flows |

## Rules

- **Metrics are for learning, not judging people.** Report by team and by ticket, not by person. No individual rankings.
- **Say what the data can't show** (points added mid-sprint can't be separated if the sprint was edited after it closed).
- **Nothing is sent or posted** without the user's confirmation of the exact text.
- **Deliver** in the reply for a quick look; as a page or document when it will be shared; as a dashboard when the user wants to track sprints over time.
