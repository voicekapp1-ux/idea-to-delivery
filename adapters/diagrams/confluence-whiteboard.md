# Confluence whiteboards

**Status:** tested

## 1. Connect

Same Atlassian connector as the docs adapter (no connector → `mermaid.md`, and say so in the preview). Before the first whiteboard write in a task, load the format guide through `executeRead` with name `getContentFormatGuide` and inputs `{toolName: "createConfluenceWhiteboard"}` (or `updateConfluenceWhiteboard`), and follow it: it defines the shape, connector and sticky elements a whiteboard accepts.

## 2. Resolve live

| Needed | How |
|---|---|
| Space | The profile's `docs_space` |
| Diagrams folder | The family's own folder; search for it, ask if unclear |
| An existing whiteboard to copy the pattern from | `getConfluenceContent` with `content_format: "svg"` |

Reading SVG gives shapes (`data-type="shape"`, `data-shape="process" | "decision" | "start-end"`), connectors (`data-type="connector"` with `begins-at` / `ends-at`), stickies and text.

## 3. Do the job

**Whiteboards are created published: there is no unpublished draft.** So the chat preview is the draft. Create the whiteboard only after the user approves.

| Job | How |
|---|---|
| Create | `createConfluenceContent`, `contentType: "whiteboard"`, the Diagrams folder as parent, title `<Name>` or `<Name> v<n>`, full SVG |
| Small fix | Patch with `updateConfluenceContent` (SVG patch, current SVG as context), after a before → after preview |
| Redraw | A new whiteboard `<Name> v<n+1>`; on the old one, add "Superseded by v<n+1>" to the title and a sticky with the link |

Never delete a whiteboard. Old versions are the user's decision.

## 4. Verify

Read it back as SVG: every connector has both ends attached (so the flow survives moving shapes), and the shape and decision counts match the preview. Give the link.

## 5. What this tool cannot do

| The skill expects | Whiteboards | What to do instead |
|---|---|---|
| A draft before publishing | None | Preview in chat first |
| Export to an image for a document or slides | Limited | Draw it in draw.io when it has to leave the docs tool |
| Precise layout for large diagrams | Hard past about 30 shapes | Use draw.io |
