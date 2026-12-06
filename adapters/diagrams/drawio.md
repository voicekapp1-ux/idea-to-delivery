# draw.io

Interactive diagrams drawn in chat, which the user can open in draw.io or export as an image or PDF.

**Status:** tested

## 1. Connect

Needs the draw.io connector: `get_drawio_reference`, `create_diagram`, `create_semantic_diagram`, `search_shapes`. No connector → `mermaid.md`, and say so in the preview.

Call `get_drawio_reference` once per conversation and per format (`xml` or `mermaid`) before the first diagram.

## 2. Resolve live

Nothing to resolve. Colours and sizes come from the diagram style guide.

## 3. Do the job

| Diagram | How |
|---|---|
| Flowcharts, swimlanes, architecture up to about 30 shapes | **XML**, shapes placed by hand, `fillColor` / `strokeColor` from the style guide. Set `routing: "libavoid"` when connectors would cross shapes |
| Sequence, state, timeline, or flowcharts over about 30 shapes | **Mermaid**, with `postLayout: "elk"` |
| Something quick and rough | `create_semantic_diagram`, only when the user asks for rough |
| Icons basic shapes can't show | `search_shapes` |

- **Chat preview sizing:** boxes about 150 × 70, columns 180 apart, at most 6 per row. A diagram saved elsewhere uses the full sizes from the style guide.
- **Swimlanes:** one lane per role from the profile.
- **Architecture:** group by system; mark integrations that are not live with dashed lines and "(not integrated yet)".
- **Leaving the chat:** keep the key and the version line on the diagram itself, since it will be read without its page.

## 4. Verify

The diagram renders in chat and the user can see it. Check every connector has both ends attached and every decision exit is labelled.

## 5. What this tool cannot do

| The skill expects | draw.io | What to do instead |
|---|---|---|
| Saving into the team's docs tool | Not directly | Export and attach, or draw it as a whiteboard instead |
| Versioning | None | Put the version and date on the diagram, and record it on the page |
