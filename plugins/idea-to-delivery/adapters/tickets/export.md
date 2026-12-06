# Export (no ticket tool connected)

Everything the skills do still works; only the writing step changes. The user pastes or imports the result.

**Status:** tested

## 1. Connect

Nothing to connect. Use this when the profile's `tickets` is `export`, when no connector is available, or when the user wants to review before anything reaches their tracker.

## 2. Resolve live

Nothing to resolve. Ask the user once for the project key or prefix they want on the tickets, if they want one, and for the board or label names to record.

## 3. Do the job

| Job | How |
|---|---|
| Create | Write one markdown file per ticket, or one file holding all of them, with the full template and a heading per ticket |
| Several tickets | Also write a CSV: `Summary,Issue type,Description,Labels,Story points,Time estimate,Parent,Links`. Most trackers import this |
| Update | Produce a before → after for the user to apply, not a whole new ticket |
| Links | A `Links:` line per ticket, using the summaries, since no keys exist yet |

Give the user the files: send them where the session can send files, otherwise say exactly where they were written. Keep the ticket numbering local (1, 2, 3…) and say plainly that these are not keys.

## 4. Verify

Nothing was written to a tool, so there is nothing to read back. Say in one line what the user has to do: import the CSV, or paste each ticket.

## 5. What this tool cannot do

| The skill expects | Export | What to do instead |
|---|---|---|
| Real ticket keys | None exist | Local numbers; the user fills in keys after import |
| Duplicate checking | No backlog to search | Say duplicates were not checked |
| Sprint and board placement | Not possible | Record the intended board and sprint as text |
| Status changes, comments, links | Not possible | List them as steps for the user |
