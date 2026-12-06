# Linear

**Status:** beta — written from Linear's documented model, not run against a live account. Resolve names live and tell the user when something doesn't match.

## 1. Connect

Needs a Linear connector (MCP). Search the connector registry if none is loaded, and offer `export.md` when there is none.

## 2. Resolve live

| Needed | How |
|---|---|
| Team | Linear's top-level unit; the profile's `tickets_project` holds the team key (e.g. `ACM`) |
| Project / cycle | Projects group work; cycles are Linear's sprints |
| Workflow states | Per team; list them before changing one |
| Labels | Per team; used where Jira would use a board filter |
| Estimates | A single estimate field, turned on per team, with a scale the team picks |

## 3. Do the job

| Job | How |
|---|---|
| Create | Issue with title, description (markdown), team, optional project, cycle, labels, assignee, estimate, parent |
| Update | Update the issue; description is markdown, so the template survives |
| Link | Issue relations: `blocks`, `related`, `duplicate`. Sub-issues cover a split |
| Comment | Comment on the issue |
| Status | Move to a workflow state |

## 4. Verify

Read the issue back and confirm state, estimate, labels, cycle and relations.

## 5. What this tool cannot do

| The skill expects | Linear | What to do instead |
|---|---|---|
| Separate story points and a time estimate | One estimate field only | Put points in the estimate; record the time estimate as a line in the description, and say so in the preview |
| Boards picking issues by filter | Views, not filters that own issues | Use labels and projects; record which view the team watches |
| A retired status like "No Longer Valid" | Cancelled state | Use Cancelled, and say in the preview that it means retired |
