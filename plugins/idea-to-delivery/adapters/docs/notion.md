# Notion

**Status:** beta — written from Notion's documented model, not run against a live account.

## 1. Connect

Needs a Notion connector (MCP). Offer `export.md` when there is none.

## 2. Resolve live

| Needed | How |
|---|---|
| Database or page | The profile's `docs_space` holds the database (requirement pages) or parent page |
| Properties | A database's own columns stand in for the header table: Page type, Status, Owner, Decisions, Last checked |
| Status values | Notion's own select values; use the team's: Draft for review, Approved, Retired |

## 3. Do the job

| Job | How |
|---|---|
| Create | A page in the database, properties set from the header table, body as blocks |
| Update | Patch the blocks that changed; keep the rest |
| Retire | Set Status to Retired and add a callout linking to the replacement |
| Decision | A row in the decisions database, numbered as the profile says |

Notion has no draft state. Create the page with Status "Draft for review"; that is the draft.

## 4. Verify

Read the page back: properties set, sections present, links resolve.

## 5. What this tool cannot do

| The skill expects | Notion | What to do instead |
|---|---|---|
| A draft invisible until published | None | Status property, plus a space the team treats as drafts |
| A header table | Database properties | Map each header row to a property; keep the names identical |
| Version messages explaining a change | Page history has no message | Add a "Changes" section at the bottom, newest first |
