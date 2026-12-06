# <Tool name>

<One line: what this tool is and which job it does here.>

**Status:** tested | beta (written from documentation, not run live)

## 1. Connect

- Connector or tools needed: `<names>`
- Load them in one call before the first step.
- Missing → tell the user which connector to add, and offer the export fallback instead. Don't fail silently.

## 2. Resolve live

Never hard-code an ID. At the start of a task, resolve and reuse:

| Needed | How |
|---|---|
| Project / workspace | |
| Board / view and how it picks items | |
| Custom fields (estimates, team) | |
| Statuses and transitions | |
| People | |

## 3. Do the job

| Job | Call | Notes |
|---|---|---|
| Create | | |
| Update | | |
| Link | | |
| Comment | | |
| Change status | | |

## 4. Verify

How to read the item back and confirm each value saved. Report anything that didn't.

## 5. What this tool cannot do

| The skill expects | This tool | What to do instead |
|---|---|---|
