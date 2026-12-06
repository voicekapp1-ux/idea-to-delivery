---
name: diagram-builder
description: Draw process flows, lifecycles, scenarios, swimlanes and architecture diagrams in one consistent style - in the team's diagram tool, previewed in chat first and saved only when the user approves. Use for "draw the flow", "diagram this scenario", "make a whiteboard", "update diagram v3", "architecture diagram", "draw this as mermaid".
---

# Diagram Builder

Draws diagrams that look the same across the team and stay in step with the pages they illustrate. Which tool comes from the team profile.

| When | Read |
|---|---|
| Always, at the start | `../../shared/working-rules.md`, `../../shared/team-profile.md` |
| Always, before drawing | `references/style-guide.md` |
| Always, before saving | `../../adapters/diagrams/<profile: diagrams>.md` |
| Roles and names on the shapes | `../../shared/glossary-and-roles.md` |
| Labels or notes quote UI texts | `../../shared/ui-language.md` |
| Checking the diagram against sources and decisions | `../../shared/sources-and-decisions.md` |

## Choose the tool

The profile's `diagrams` is the default. Override it when the diagram calls for it:

| Diagram | Tool |
|---|---|
| A flow that lives on a page in the docs tool | The docs tool's own whiteboard, when it has one |
| Large, formal diagrams with precise layout: architecture, integrations, many swimlanes, more than about 30 shapes | draw.io |
| A diagram that leaves the docs tool (a document, slides, a letter) | draw.io, which exports an image or PDF |
| A diagram that lives in a file the team edits, or a tool with no diagram connector | Mermaid |
| A quick sketch to think with | In the chat only; nothing is saved |

If the user names a tool, use it.

## Flow

1. **Gather the content from sources, not memory.** Read the page the diagram belongs to and the decisions it relies on. List the steps, actors, decisions and exception paths, each with its source.
2. **Check it agrees.** Compare the steps with the latest decisions. If an existing diagram or a source conflicts with a newer decision, list the conflict and ask; never draw over it silently.
3. **Preview in chat** in the team's colours. This is the draft.
4. **Wait for approval.** Changes go round the preview again.
5. **Save** through the adapter, confirm it saved, and give the link.
6. **Link and version:** the page section it illustrates gets the link with a version and date ("v3.3, 22 Nov 2026"), through page-writer (a page draft, confirmed separately).

## Rules

- **Never delete a diagram.** A redraw is a new version; the old one is marked "Superseded by vX". Old versions are kept, never removed: the label is how the history stays readable.
- **Every step says who acts:** "Merchant: …", "Customer: …", "System: …", using the profile's roles.
- **Every rule on the diagram has a source:** a note citing the decision, article or answer.
- **UI texts** on a diagram are copied exactly; status names use the decided names.
- **No personal data** in examples.
- **One diagram, one story:** more than about 20 steps means it should be split (for example, before signing and after signing).

## Quality check before the preview

- Every actor colour matches the key; the key line is present.
- Every decision shape has labelled exits (Yes / No or named options), and every path ends.
- Exception paths are marked and either stop or rejoin the main flow.
- No step contradicts the latest decisions (list the IDs checked).
- Title, one-line description, version and date are present.
