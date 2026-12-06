# Flow report (Kanban and other teams without sprints)

For a team whose profile says `cadence: flow`. There is no commitment to measure against, so the report looks at how work moves: how much finishes, how long it takes, and what is stuck now.

## The data

- Every item that finished in the period (default: the last 12 weeks), with the date it **started** and the date it **finished**.
- Every item in progress now, with the date it started.
- Status history (the changelog) for both. Pull it once, save it to a file, and compute in code.

**Started** is the first move into the first in-progress column the team names (the profile's `wip_limits` names it; if it's missing, ask once and offer to record it there, with the user's yes). Creation is not a start: an item that waited six weeks in the backlog hadn't started. **Finished** is the first move into a done status. Retired items (`retired_status`) are not finished: leave them out of every measure, and count them separately.

## Measures

| Measure | How | Read it as |
|---|---|---|
| Throughput | Items finished per week, for each of the last 12 weeks | A range, not an average: "4 to 9 a week, usually 6" |
| Cycle time | Finished date − started date, in calendar days | Report the 50th and 85th percentiles. Never the average: a few slow items distort it |
| Work in progress | Items started and not finished, today, by column | Against the team's WIP limits, column by column |
| Work item age | Today − started date, for each item in progress | Any item older than the 85th percentile cycle time is at risk. These are the report's most useful lines |
| Blocked time | Time spent in a blocked or waiting status, where the board has one | Who or what it waited on, from the comments |
| Arrivals vs departures | Items started vs items finished, per week | Starting more than finishing means WIP is growing, and cycle time will follow |

Count items, not points. Flow teams usually don't estimate, and the counts work because items are kept roughly the same size (see "Right-sizing" in `../../story-writer/references/estimates.md`).

With fewer than about 15 finished items, say the sample is small and show the raw list instead of percentiles.

## Forecasting

Two questions come up, and both get a range with a confidence, never a single date:

- **"When will these N items be done?"** Use the weekly throughput from the last 12 weeks. Run a simple simulation in code (sample a past week's throughput at random, repeat until N items are done, do this a few thousand times) and report the 50% and 85% dates: "50% likely by 14 Feb, 85% by 7 Mar."
- **"How many items by this date?"** The same simulation, run to the date: "85% likely to finish at least 11; 50% likely at least 15."

Say what the forecast assumes: the team, the WIP limits and the item size stay about the same. If any of those are changing, say the forecast is weaker for it.

## Report layout

1. **One-line verdict:** "Finished 27 items in 4 weeks (5 to 9 a week); 85% of items finish within 11 days; 3 items are older than that now."
2. **The numbers table** above, with the last period beside it as a trend.
3. **At risk now:** each aging item, its column, its age, and what it is waiting on, from the comments.
4. **WIP:** columns over their limit, and since when.
5. **Forecast**, when the user asked for one.
6. **For the manager** (optional): 3-5 lines in plain words.

## Replenishment instead of capacity planning

A flow team doesn't fill a sprint; it pulls when a column has room. Instead of `capacity.md`:

- How many items to have ready: about one review period of throughput (the profile's `review_cadence`), e.g. 2 weeks × 6 a week ≈ 12 ready items.
- Which ones: from the top of the ready backlog (backlog-grooming), right-sized, with the Definition of Ready met.
- Moving items into the ready column follows story-writer's rules and needs confirmation, like any other change.

## Rules

The rules in `../SKILL.md` apply unchanged: real data only, by team and never by person, and nothing posted without the user's yes. A cycle-time chart that singles out a person's items is a ranking; don't make one.
