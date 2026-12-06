# Adapters

A skill describes the job: "create the ticket", "publish the page", "draw the flow". An adapter says how that job is done in one tool. Swapping tools means swapping an adapter, not rewriting a skill.

```
skill (what and why)  →  adapter (how, in this tool)  →  the tool
```

The profile's `tickets`, `docs`, `diagrams` and `tests` name which adapter each skill reads.

| Job | Adapters here | Tested |
|---|---|---|
| Tickets | `tickets/jira.md`, `tickets/linear.md`, `tickets/azure-devops.md`, `tickets/github-issues.md`, `tickets/clickup.md`, `tickets/trello.md`, `tickets/asana.md`, `tickets/monday.md`, `tickets/export.md` | Jira |
| Docs | `docs/confluence.md`, `docs/notion.md`, `docs/google-docs.md`, `docs/sharepoint.md`, `docs/onedrive.md`, `docs/obsidian.md`, `docs/export.md` | Confluence |
| Diagrams | `diagrams/drawio.md`, `diagrams/confluence-whiteboard.md`, `diagrams/miro.md`, `diagrams/figma.md`, `diagrams/mermaid.md` | draw.io, whiteboards, Mermaid |
| Test cases | `tests/csv.md`, `tests/aio.md`, `tests/xray.md`, `tests/testrail.md`, `tests/zephyr.md` | CSV, AIO (file format) |

Adapters marked **beta** below the title were written from the tool's documentation and have not been run against a live account. Treat their field names as a starting point: resolve what you can live, and tell the user when something doesn't match.

## Every adapter says

1. **Connect:** which connector or tool is needed, and what to do when it is missing.
2. **Resolve live:** how to find projects, boards, fields and spaces at run time, instead of writing IDs down.
3. **Do the job:** create, update, link, comment, publish, with the exact calls.
4. **Verify:** how to read the result back and confirm it saved.
5. **What this tool cannot do:** every field or step the skill expects that the tool has no place for. This section is not optional. A skill never silently drops a value: it says in the preview where the value went instead.

## The export fallback

With no connector, every skill still works: `tickets/export.md` and `docs/export.md` produce a markdown or CSV file to paste or import by hand, `diagrams/mermaid.md` draws in the reply with no tool, and `tests/csv.md` builds a file any test tool imports. Nothing is lost except the writing step.

## Adding your own tool

Copy `_template.md`, fill in the five sections, save it as `.idea-to-delivery/adapters/<job>/<tool>.md` in your project or `~/.idea-to-delivery/adapters/<job>/<tool>.md` (never inside this plugin's folder: an update replaces it), and set the profile to its name. Skills look there before they look here. The `team-profile-setup` skill can do this with you: it looks at what the connector offers, maps it to the jobs, and shows you the adapter before saving it.
