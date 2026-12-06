# SharePoint

Requirement pages as Word documents in a SharePoint document library (or OneDrive), or as SharePoint site pages.

**Status:** beta — written from SharePoint's documentation, not run against a live account.

**SharePoint or OneDrive?** A SharePoint library belongs to the team: pick it for pages the team owns. One person's working files, shared by link, are `onedrive.md`.

## 1. Connect

Needs the Microsoft 365 connector. It searches and reads SharePoint and OneDrive for anyone connected; creating and updating files needs its write actions, which a tenant admin turns on. Read-only → offer `export.md`, and say write actions are off.

**Prefer Word documents in a library.** The connector creates and updates files; it has no tool for site pages. Site pages need the Graph pages API (`POST /sites/{site-id}/pages`, then `.../microsoft.graph.sitePage/publish`, `Sites.ReadWrite.All`): use them only when the team has a connector that does this.

## 2. Resolve live

| Needed | How |
|---|---|
| Space | The profile's `docs_space` names the site and library; find it by search once |
| Family hub | A folder per family, with a hub document linking its children |
| Drafts | Check the library's versioning: major and minor versions means minor versions are drafts |

## 3. Do the job

| Job | Word documents | Site pages |
|---|---|---|
| Create | A `.docx` in the family folder, header table at the top, status DRAFT FOR REVIEW | Created unpublished: a draft until published |
| Update | Read the file in full, change only agreed sections, save | Edit, save as draft |
| Publish | Only on the user's word: status row, hub link table; publish a major version if the library uses minor ones | Publish (an approval flow, if on, holds it until approved) |
| Retire | Status RETIRED, a line linking the replacement, `RETIRED - ` in the file name | Same, on the page |

## 4. Verify

Read the file back: header table, sections, table counts, links. Give the link.

## 5. What this tool cannot do

| The skill expects | SharePoint | What to do instead |
|---|---|---|
| A hidden draft of a document | Only with minor versioning; otherwise every save is visible | Status row DRAFT FOR REVIEW, or a Drafts folder the team agrees on |
| Version messages | Check-in comments, only when check-out is required | A "Changes" section at the bottom, newest first |
| Site pages through the connector | No pages tool | Word documents, or export a page for the user to paste |
| Deleting a page | Possible, never allowed here | Retire it as above |
| Permissions | Not here | The user sets them in SharePoint |
