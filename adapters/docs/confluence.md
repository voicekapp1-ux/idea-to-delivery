# Confluence

Requirement pages in a Confluence space, through the Atlassian connector.

**Status:** tested

## 1. Connect

Same connector as Jira (see `../tickets/jira.md`). Tools: `getConfluenceContent`, `searchConfluence`, `createConfluenceContent`, `updateConfluenceContent`, plus `getContentFormatGuide` through `executeRead`.

No connector → offer `export.md`.

## 2. Resolve live

| Needed | How |
|---|---|
| Site | cloudId from `getAccessibleAtlassianResources` |
| Space | The profile's `docs_space`; resolve its id once per session |
| Parent page | Search for the family hub by title; ask if unclear |
| Format guide | `getContentFormatGuide` once per task, with `{toolName: "createConfluencePage"}` or `{toolName: "updateConfluencePage"}`. Follow it |
| Space instructions | Some spaces carry their own writing rules. Check once, and follow them over this file |

## 3. Do the job

**Search first.** `searchConfluence` with CQL, e.g. `space = "PAY" AND type = page AND title ~ "Missing cases"`. If a page on the topic exists, update it instead of making a second one.

| Job | How |
|---|---|
| Create | `createConfluenceContent`, `contentType: "page"`, `draft: true`, parent, title, body |
| Read back | Read the draft to confirm it saved; give the link |
| Publish | Only on the user's word. Then, after confirmation, add the page to the parent hub's page table |
| Update | Read the page in full with its `snapshotToken` → change only what's needed → save with a version message saying what changed and why |
| Retire | Set the status row to RETIRED, add a line at the top linking to the replacement, keep the content |

Prefer HTML when the page has tables, status labels or task lists, and read existing pages as HTML before editing so nothing rich is lost.

If the snapshot is stale, re-read and reapply; never write over someone else's change.

## 4. Verify

Read the page back after writing. Confirm the header table, the sections and any table counts. Give the link.

## 5. What this tool cannot do

| The skill expects | Confluence | What to do instead |
|---|---|---|
| Deleting a page | Possible, never allowed here | Mark RETIRED and link the replacement |
| A whiteboard saved as a draft | Whiteboards are created published | Preview the diagram in chat first; create only after approval (`../diagrams/confluence-whiteboard.md`) |
| Changing who can see a page | Not available here | Tell the user to set permissions in Confluence |
