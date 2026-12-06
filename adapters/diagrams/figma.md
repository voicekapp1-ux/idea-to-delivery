# Figma and FigJam

Diagrams drawn on FigJam boards, and Figma design files read (never edited) as a source for stories and UI texts.

**Status:** beta — written from Figma's MCP server documentation, not run against a live account.

## 1. Connect

Needs Figma's official MCP server, remote (`https://mcp.figma.com/mcp`, Figma sign-in). Writing to FigJam works only on the remote server. Read tools are rate-limited by the file's plan and the user's seat; Starter plans and View seats get a handful of calls a month, so read only the frames needed. No connector → `mermaid.md`, or `drawio.md` for precise layout.

## 2. Resolve live

| Needed | How |
|---|---|
| Design file and frames | The story's design link. The remote server needs a link to the layer, not "my selection" |
| A FigJam board | The profile's `diagrams_location`, or a new file from `create_new_file` (it lands in the user's drafts) |
| An existing diagram | `get_figjam` (XML outline plus screenshots) |

## 3. Do the job

**FigJam diagrams.** The chat preview is the draft; write only after approval.

| Job | How |
|---|---|
| Create | `generate_diagram` from Mermaid (flowchart, sequence, state, architecture, Gantt, ER), into a new or the agreed board |
| Style, lanes, notes | `use_figma` on the generated diagram: colours from the style guide, one section per role, sticky notes citing sources |
| Redraw | A new diagram `<Name> v<n+1>`; mark the old one "Superseded by v<n+1>" |

**Design files: read only.** `get_metadata` for frame names and ids, `get_screenshot` to see a frame, `get_design_context` for its text and structure, `get_comments` for open design questions. Copy UI texts exactly as the file has them, and link each frame by its URL with `node-id`. Never call a write tool on a design file.

## 4. Verify

Read the board back with `get_figjam`: every connector attached, every decision exit labelled, counts match the preview. Give the link.

## 5. What this tool cannot do

| The skill expects | Figma | What to do instead |
|---|---|---|
| Editing a design | Possible (`use_figma`), never allowed here | Tell the designer; list the text or frame to change |
| A board others can't see | Only the user's drafts | Create there; the user moves it to the team project |
| Versioning | No version labels through the server | Version in the diagram title and on the page |
| Exact colours from Mermaid | Not documented that `classDef` colours carry over | Check the result; restyle with `use_figma`, or say so in the reply |
| Many reads on a Starter plan | A few calls a month | Ask for the exact frame links; fall back to screenshots the user pastes |
