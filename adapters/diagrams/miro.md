# Miro

Flows and swimlanes drawn on a Miro board the team already works on.

**Status:** beta — written from Miro's documentation, not run against a live account.

## 1. Connect

Needs Miro's own MCP server (`https://mcp.miro.com`, OAuth; on Enterprise plans an admin may need to enable it). Before the first write in a conversation, call `canvas_get_canvas_composer_skill` and follow it: it defines the SVG format the board accepts. Add `canvas_load_format_skill` for diagramming guidance. No connector → `mermaid.md`.

## 2. Resolve live

| Needed | How |
|---|---|
| Board | The profile's `diagrams_location`; otherwise `content_search` by title, ask if unclear |
| Where to draw | A frame per diagram; read only that frame (`canvas_read_as_svg`), not the whole board |
| A diagram to copy the pattern from | `canvas_read_as_svg` on its frame |

## 3. Do the job

**There is no draft: items appear on the board as soon as they are written.** The chat preview is the draft; write only after approval.

| Job | How |
|---|---|
| Create | `canvas_create_from_svg`: one frame titled `<Name> v<n>`, shapes, connectors, notes inside it |
| Small fix | `canvas_update_from_svg` with the current SVG as the base, after a before → after preview |
| Redraw | A new frame `<Name> v<n+1>`; on the old frame, add "Superseded by v<n+1>" to its title |
| Comment | `comment_create` on the frame, when asked |

Style guide mapping: fills and strokes go on shapes as SVG `fill` / `stroke`; one lane per role as a labelled rectangle (or frame) behind its steps; decision exits as labelled connectors; notes as sticky notes. Keep the key and version line inside the frame.

## 4. Verify

Read the frame back as SVG: every connector has both ends attached, shape and decision counts match the preview. Give the board link.

## 5. What this tool cannot do

| The skill expects | Miro | What to do instead |
|---|---|---|
| A draft before publishing | None | Preview in chat first |
| Exact style-guide colours on notes | Sticky notes take Miro's own colour set | Nearest yellow; say so in the preview |
| Removing items | Possible, consent-gated; never allowed here | Mark superseded; removal is the user's call |
| Versioning | Board history only, no version labels | Version in the frame title and on the page |
| Very large boards | Reads past a few hundred items are slow and rate-limited | Work frame by frame |
