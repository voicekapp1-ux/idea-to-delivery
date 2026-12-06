# Google Docs

Requirement pages as Google Docs in a shared Google Drive folder.

**Status:** beta — written from Google Docs' documentation, not run against a live account.

## 1. Connect

Needs the Google Drive connector (`search_files`, `read_file_content`, `create_file`, `update_file`, `list_file_revisions`) to find, read and create docs. Editing an existing doc's text needs the Google Docs connector as well: Drive alone changes a file's details, not its body. No connector → offer `export.md`.

## 2. Resolve live

| Needed | How |
|---|---|
| Space | The profile's `docs_space` names the shared folder; `search_files` for it once, keep its id |
| Family hub | A subfolder per family, holding a hub doc that links its children |
| Existing page | `search_files` with `title contains` inside the folder (`'<id>' in ancestors`) |

## 3. Do the job

| Job | How |
|---|---|
| Create | `create_file` with HTML content (`contentMimeType: "text/html"`), `parentId` the family folder; it converts to a Google Doc. Title starts `[DRAFT] ` |
| Header table | A table at the top of the doc; Docs has no page properties |
| Update | Read the doc in full first; change only the agreed sections with the Docs connector. No Docs connector → give the before → after for the user to paste |
| Publish | Only on the user's word: drop the `[DRAFT] ` prefix, set the status row, add the doc to the hub's link table |
| Retire | Status row RETIRED, a line at the top linking the replacement, title prefix `[RETIRED] ` |
| Comments | `read_file_content` with `includeComments: true` before an update, so open threads aren't lost |

## 4. Verify

Read the doc back: header table, sections and tables survived the conversion, links resolve. Give the link.

## 5. What this tool cannot do

| The skill expects | Google Docs | What to do instead |
|---|---|---|
| A draft others can't see | None: a doc in a shared folder is visible at once | `[DRAFT] ` title and status row; or a Drafts folder the team agrees on, moved on publish |
| Version messages | Named versions only in the app (File → Version history), up to 40 per doc | A "Changes" section at the bottom, newest first |
| Renaming or moving a doc the connector didn't create | Drive refuses it | Tell the user to rename or move it by hand |
| Deleting a page | Possible (trash), never allowed here | Retire it as above |
| Changing who can see a doc | Not here | The user sets sharing in Drive |
