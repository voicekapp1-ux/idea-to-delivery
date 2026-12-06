# OneDrive

Requirement pages as Word documents in one person's OneDrive, shared by link.

**Status:** beta — written from OneDrive's documentation, not run against a live account.

**OneDrive or SharePoint?** OneDrive holds one person's files, private until shared. Pick it for a working draft, or a team with no shared library. Pages the team owns long-term belong in a SharePoint library (`sharepoint.md`).

## 1. Connect

The Microsoft 365 connector, as in `sharepoint.md`. With a work or school account, creating and updating files needs write actions that a tenant admin turns on. A personal Microsoft account (Free, Pro, Max and Ultra plans) connects OneDrive with write actions available, no admin needed. Read-only or none → `export.md`.

## 2. Resolve live

| Needed | How |
|---|---|
| Space | The profile's `docs_space` names a OneDrive folder; find it by search once |
| Family hub | A subfolder per family, with a hub document linking its children |
| Who can see it | Ask the user: a new file is private, a file in a shared folder is not |

## 3. Do the job

The Word-document mechanics (create, update, retire, header table, status row) are the same as `sharepoint.md`, "Word documents" column.

| Job | How |
|---|---|
| Draft | Create the file in a folder that isn't shared: OneDrive keeps it private, so it is a real draft |
| Publish | Only on the user's word. Move it to the shared family folder (the user moves it if the connector can't), or the user shares a link. Sharing is the user's step |
| Hub | Add the new document to the hub's link table, in the same confirmed change |

## 4. Verify

Read the file back: header table, sections, table counts, links. Say who can open it (private, shared folder, or link).

## 5. What this tool cannot do

| The skill expects | OneDrive | What to do instead |
|---|---|---|
| A space the team owns | Files belong to one person; when their account is deleted, the files are kept only for the admin's retention period | Move published pages to a SharePoint library |
| Draft and published versions | One version line; "publish" means sharing | Private folder = draft; shared folder = published |
| Version messages | None | A "Changes" section at the bottom, newest first |
| Sharing a link | Not done here | The user shares it, and chooses who gets access |
| Deleting a page | Possible, never allowed here | Retire it as in `sharepoint.md` |
