# Obsidian

Requirement pages as notes in an Obsidian vault, and the vault's meeting and working notes as a source. Obsidian notes are plain markdown, so the page templates fit without conversion.

**Status:** beta — written from an Obsidian connector's tool descriptions and problems found in real vaults, not yet run end to end with this plugin.

**Whose vault?** A vault is often one person's. Pages there are working notes the team can't see, unless the vault is shared (Obsidian Sync, a git repository, a shared drive). Ask once, and offer to record it in the profile (with the user's yes): a personal vault suits drafts and analysis; pages the whole team must read belong in a shared vault or a shared docs tool.

## 1. Connect

Two routes, both previewed the same way:

- **An Obsidian connector** (MCP; there is no official one, and community servers run alongside Obsidian's Local REST API plugin). Tools like `vault_read`, `vault_write`, `vault_patch`, `vault_move`, `vault_list`, `vault_get_document_map`, `search_query`.
- **The vault folder itself**, when the session can reach it on disk: a vault is a folder of `.md` files, so notes are read and written as files. The profile's `docs_space` holds the vault path and the folder for requirement pages.

Neither → `export.md`, and the user pastes the markdown into Obsidian.

## 2. Resolve live

| Needed | How |
|---|---|
| Folder for requirement pages | The profile's `docs_space`; list it once (`vault_list`) |
| Existing pages, decision logs | `search_query` by folder, tag or frontmatter (`type: decision-log`) |
| Sources (meeting notes, daily notes) | `search_query` by folder, tag or date; read each in full |
| A note's sections before editing | `vault_get_document_map`: heading paths and a version token |

## 3. Do the job

| Job | How |
|---|---|
| Create | A new note: frontmatter for the header table (`page_type`, `status: draft`, `owner`, `decisions`, `last_checked`), then the template body. **Read the path first**: `vault_write` overwrites an existing note without warning |
| Update | `vault_patch` on the heading that changed, with the map's version token as `ifMatch`, so a note edited meanwhile isn't overwritten |
| Hub and children | A folder per family, with a hub note linking each child as `[[Child page]]` |
| Decision log | One note; each decision appended as a row or a heading, numbered as the profile says |
| Links | `[[wikilinks]]` inside the vault; normal markdown links to tickets and outside pages |
| Diagrams | A ```` ```mermaid ```` block in the note: Obsidian draws it with no plugin (pairs with `../diagrams/mermaid.md`) |
| Publish | `status: approved`, only on the user's word |
| Retire | `status: retired`, a callout linking the replacement, then `vault_move` into the archive folder (it keeps links working). Never delete |

## 4. Verify

Read the note back after every write. **Check the frontmatter types**: a patched number or true/false can come back as quoted text (`"3"` instead of `3`), which breaks any query that compares it. If it does, rewrite the note's frontmatter whole, by hand, rather than patching field by field.

## 5. What this tool cannot do

| The skill expects | Obsidian | What to do instead |
|---|---|---|
| A draft hidden until published | No draft state | `status: draft` in the frontmatter, and a Drafts folder if the team wants one |
| Version messages | No page history in the vault (only the File recovery plugin, or git if the vault uses it) | A "Changes" section at the bottom, newest first |
| Comments and review threads | None | An "Open questions" section, with who must answer |
| Seeing the page as it renders | The connector returns raw markdown only | Write plain markdown. No Dataview or other plugin blocks unless the team already uses them, and then ask the user to check the page in Reading view |
| Changing settings or plugins | Writes into `.obsidian/` can report success and not persist | Never touch `.obsidian/`; give the user the steps instead |
| An empty folder for a new family | Folders with no visible note may not show | Create the hub note first, then the children |
| Visibility for the team | Depends on how the vault is shared | Say so in the preview when the vault is personal |
