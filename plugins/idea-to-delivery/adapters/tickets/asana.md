# Asana

Tasks in Asana projects, through Asana's MCP server.

**Status:** beta — written from Asana's documentation, not run against a live account.

## 1. Connect

Needs the Asana MCP server, V2 (`https://mcp.asana.com/v2/mcp`); the old `/sse` server shuts down in August 2026. No connector → offer `export.md`.

## 2. Resolve live

| Needed | How |
|---|---|
| Workspace, project | `get_me`, then `search_objects` or `get_projects`. The profile's `tickets_project` holds the project |
| Board columns | Sections: `get_project` with sections |
| Custom fields | Read from `get_task` on an existing task: points, status, sprint |
| People | `get_users`, `get_user` |

## 3. Do the job

| Job | How |
|---|---|
| Create | `create_tasks`: name, description, project, section, assignee, custom fields |
| Update | `update_tasks`: fields, parent, dependencies, projects |
| Blocks | Dependencies in `update_tasks` |
| Comment | `add_comment` (`text` or `html_text`) |
| Status | Move to a section, or set the team's status custom field |

## 4. Verify

`get_task`: section, custom fields, parent, dependencies, description. History is in `get_task_stories`.

## 5. What this tool cannot do

| The skill expects | Asana | What to do instead |
|---|---|---|
| Markdown description | Rich text (HTML): headings `<h1>`, `<h2>` only | Template headings as `<h2>`, lists as `<ul>`; same order. Check live whether the tool takes markdown |
| Story points and time estimate | Estimated time only with time tracking (Business and above); points need a number field | Use what exists; otherwise a line in the description |
| Sprints | None | A section, project or custom field per sprint, as the team does it |
| Blocks | Dependencies, on paid plans | Use them; else a "Blocked by" line |
| Relates, duplicate | No link types | Task link in a comment; retire the duplicate |
| Retired status | Complete or not, no workflow | A "No Longer Valid" section or status option. Don't mark complete: reports read it as done. Never `delete_task` |
| Epic | Parent tasks only | Parent task, or the team's epic project |
| Boards picking by filter | Board view = a project's sections | Add the task to each project the board needs (multi-homing) |
| Search | `search_tasks` is Premium only | Without it, read `get_tasks` by project |
