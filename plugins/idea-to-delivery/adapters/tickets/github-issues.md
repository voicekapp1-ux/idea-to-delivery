# GitHub Issues

Issues in a GitHub repository, planned on a GitHub Projects board, through GitHub's MCP server.

**Status:** beta — written from GitHub's documentation, not run against a live account.

## 1. Connect

Needs the GitHub MCP server (remote: `https://api.githubcopilot.com/mcp/`). Its `projects` toolset is off by default: without it, no iterations, estimates or board placement. No connector → offer `export.md`.

## 2. Resolve live

| Needed | How |
|---|---|
| Repository | The profile's `tickets_project` holds `owner/repo` |
| Board | A Projects board: `projects_list` (`list_projects`), then `list_project_fields`, `list_project_views` |
| Issue types | `list_issue_types` (set per organisation; personal repos have none) |
| Estimates, sprints | Project fields: a number field for points, an iteration field for sprints. Names are the team's own |
| Status | Open/closed on the issue; the board's own Status field for columns |
| People | GitHub logins with access to the repo |

## 3. Do the job

| Job | How |
|---|---|
| Create | `issue_write` (`create`): title, body (markdown), labels, assignees, milestone, `type`, `parent_issue_number` |
| Board, sprint, points | `projects_write` `add_project_item`, then `update_project_item` for Status, iteration and number fields |
| Update | `issue_write` (`update`); labels replace the whole list |
| Link | Blocks: issue dependencies (`issue_dependency_write`, feature-gated, check live). Split: `sub_issue_write` |
| Comment | `add_issue_comment` |
| Status | Board Status via `projects_write`; retire with `state: closed`, `state_reason: not_planned` |

## 4. Verify

`issue_read` (`get`, `get_sub_issues`) and `projects_get` (`get_project_item`): labels, type, parent, iteration, points, Status, state reason.

## 5. What this tool cannot do

| The skill expects | GitHub | What to do instead |
|---|---|---|
| Story points and a time estimate | No built-in estimates | Two number fields on the board if the team has them; otherwise points in one, time as a line in the body |
| Sprints | Project iteration field, or milestones | Use the team's iteration field; milestones only if that is what they plan with |
| "Relates to" | No relation type | Mention `#123` in the body; GitHub cross-references it |
| Duplicate | Close with `state_reason: duplicate` and `duplicate_of` | Use it only when retiring the duplicate |
| Retired status | Closed as "not planned" | Use it, and say in the preview it means retired. Never delete |
| Epic | Sub-issues, or an "Epic" issue type if the org has one | Parent issue via `parent_issue_number` |
| Boards picking by filter | Views filter; auto-add workflows add by filter | Add the item to the project; set the fields the view filters on |
| Web link to a page | No remote links | Put the link in the body under Sources |
| Field change history (sprint reports) | Issue timeline only; board field history not exposed (check live) | Say scope at sprint start is approximate |
