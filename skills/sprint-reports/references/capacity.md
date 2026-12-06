# Capacity planning

## 1. Available hours

Ask, don't assume:

- Who is on the team this sprint (start from the profile's `team_shape`), and each person's days off (leave, public holidays, training).
- Focus hours per day (a common default is 6 of 8; the user decides).
- Time reserved for support, bug fixing or meetings.

`Capacity (hours) = Σ (working days − days off) × focus hours − reserved hours`

Show development and QA capacity separately: on a small team, QA time is often what limits the sprint.

## 2. Compare with history

Average completed points over the last 3 sprints. If capacity this sprint is lower than usual (leave, holidays), scale the average down by the same ratio.

## 3. Suggest the load

- Target: the lower of the history-based points and the hour-based capacity (the time estimates of the candidate stories summed).
- Fill from the top of the ready backlog (Definition of Ready met; see backlog-grooming).
- Keep about 10-15% slack for bugs and surprises unless the user says otherwise.
- Flag: stories over 5 points, stories with unconfirmed assumptions, dependencies on another team, QA-heavy stories bunching at the end.

## Output

`Person or role | Days available | Focus h/day | Hours`, the total capacity, the history average, the suggested load, then the proposed sprint list `Key | Summary | Estimate | Ready? | Risk`. Moving tickets into the sprint happens only after confirmation.
