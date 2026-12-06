# Mermaid

Diagrams as text. Works anywhere: a page, a repo, a ticket, a chat message.

**Status:** tested

## 1. Connect

Nothing to connect. Use when the profile's `diagrams` is `mermaid`, when no diagram connector is available, or when the diagram belongs in a file the team edits.

## 2. Resolve live

Nothing to resolve. Check once whether the target renders Mermaid: most docs tools, repos and chat apps do; some need a plugin.

## 3. Do the job

| Diagram | Mermaid type |
|---|---|
| Process flow | `flowchart LR` |
| Swimlanes | `flowchart` with `subgraph` per role |
| Lifecycle or statuses | `stateDiagram-v2` |
| Who calls whom, in order | `sequenceDiagram` |
| Plan over time | `gantt` |

- Colours from the style guide with `classDef`, one class per role, applied to every node.
- Keep the key as a comment line and as a `subgraph` legend when the diagram will be read on its own.
- Put the title, one-line description and version in a comment at the top, and on the page that holds it.

## 4. Verify

Render it in chat before saving so the user sees it. Check every branch ends somewhere and every decision exit is labelled.

## 5. What this tool cannot do

| The skill expects | Mermaid | What to do instead |
|---|---|---|
| Exact placement | Layout is automatic | Accept it, or use draw.io when placement matters |
| Sticky notes citing sources | None | A note node per rule, or a table under the diagram |
| Editing by someone without Mermaid | Text only | Export a picture from a renderer, or use a drawing tool |
