# Export (no docs tool connected)

**Status:** tested

## 1. Connect

Nothing to connect. Use when the profile's `docs` is `export`, or no docs connector is available.

## 2. Resolve live

Ask once where the page will end up, so the title and parent make sense when the user pastes it.

## 3. Do the job

| Job | How |
|---|---|
| New page | One markdown file per page, with the same header table and sections the page templates define |
| Hub and children | A folder of files, plus the hub file listing them |
| Update | A before → after of the changed sections only |
| Decision added | The decision row, ready to paste into the team's log, with its number |

Give the user the files: send them where the session can send files, otherwise say exactly where they were written. When the team has no docs tool at all, offer to keep the pages as artifacts instead, so they have a link to share.

## 4. Verify

Nothing was written to a tool. Say in one line what the user has to do with the file.

## 5. What this tool cannot do

| The skill expects | Export | What to do instead |
|---|---|---|
| Finding an existing page to update | Nothing to search | Ask the user to paste the current page before any update |
| Page links between pages | No URLs yet | Use titles, and note that links need filling in after publishing |
| Draft then publish | No such states | The file itself is the draft |
