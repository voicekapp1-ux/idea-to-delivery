# Jira

Tickets in a Jira project, through the Atlassian connector.

**Status:** tested

## 1. Connect

Load the Atlassian tools in ONE call before the first Jira step, e.g.
`select:mcp__Atlassian_MCP__discover,mcp__Atlassian_MCP__executeRead,mcp__Atlassian_MCP__executeWrite,mcp__Atlassian_MCP__createJiraIssue,mcp__Atlassian_MCP__editJiraIssue,mcp__Atlassian_MCP__getJiraIssue,mcp__Atlassian_MCP__searchJiraIssuesUsingJql,mcp__Atlassian_MCP__transitionJiraIssue`

- Direct tools: `createJiraIssue`, `editJiraIssue`, `getJiraIssue`, `searchJiraIssuesUsingJql`, `transitionJiraIssue`, `addOrEditJiraIssueComment`, `listJiraIssueComments`.
- Everything else (`listJiraBoards`, `getJiraBoardConfig`, `listJiraFilters`, `listJiraBoardSprints`, `listJiraIssueAssignableUsers`, `createJiraIssueLink`, `createJiraIssueRemoteIssueLink`, `listJiraIssueChangelogs`) goes through `discover` → `executeRead` / `executeWrite`. Call `discover` once per session for the exact names and inputs, then reuse them.
- No connector → tell the user to add Atlassian in their connectors, and offer `export.md` instead.

## 2. Resolve live

Resolve once per session and reuse. Never write an ID into the profile.

| Needed | How |
|---|---|
| Site | `getAccessibleAtlassianResources` → cloudId. Pass cloudId as a top-level argument on every execute call, never inside `inputs` |
| Project | The profile's `tickets_project`. Confirm its issue types once per session |
| Boards | `listJiraBoards` (projectKeyOrId, type `all`) → `getJiraBoardConfig` → `filter.id` → `listJiraFilters` (ONE id per call) → read the filter's JQL |
| Custom fields (story points, team) | `getJiraIssue` on an existing ticket with view `evidence` or `full`; values appear under `fields.customFields`. Field ids differ per site |
| Sprints | `listJiraBoardSprints` (active, then future) |
| People | `listJiraIssueAssignableUsers`; "me" → `atlassianUserInfo` |
| Statuses | The project's own workflow; list transitions before changing one |

**Reading a board's filter:**

- `labels = x` → add label `x` exactly as written (case-sensitive)
- `"Team[Team]" = <uuid>` → set the team field to that uuid. Several teams → ask which
- only `project = X` → nothing extra
- anything else (status, component, assignee conditions) → tell the user what the filter needs; do not guess

Several boards → combine their labels. Only one team value is possible, so if two boards need different teams, ask.

## 3. Do the job

| Job | Call | Notes |
|---|---|---|
| Create | `createJiraIssue` | cloudId, projectKey, issueType, summary, description (markdown), labels, optional priority, assignee, parent, assignToSprint, additional_fields (team) |
| Estimates | `editJiraIssue` after create | Story points and the time estimate are usually not on the create screen. Time format: `30m`, `4h`, `1d`, `1w`, `1d 4h` |
| Update | `getJiraIssue` → merge → `editJiraIssue` | Labels replace the whole list: always send the full combined list |
| Link | `createJiraIssueLink` via `executeWrite` | linkType, inwardIssue, outwardIssue. Create every ticket first, then the links |
| Web link to a page | `createJiraIssueRemoteIssueLink` | Check `listJiraIssueRemoteIssueLinks` first: the same link added twice shows twice |
| Comment | `addOrEditJiraIssueComment` | Only the text the user approved |
| Status | `transitionJiraIssue` | Only when asked; list available transitions if unsure |

**Create exactly once.** If a create call errors or times out, search before any retry: `project = X AND summary ~ "<summary>" AND created >= -1h`. If the issue exists, continue with that key. If only the sprint assignment failed, the issue exists: do not recreate.

**Ambiguous link names.** Some sites have two link types with the same name (two kinds of "Blocks"). The connector then refuses the name as ambiguous and will not take an id. Check with the team which one they use, and create that link from Jira's own page in the browser with the user's yes:
`POST /rest/api/3/issueLink` with `{"type":{"id":"<id>"},"inwardIssue":{"key":"<blocker>"},"outwardIssue":{"key":"<blocked>"}}` and header `X-Atlassian-Token: no-check`. Read the links back to confirm.

## 4. Verify

`getJiraIssue` (view `evidence`) after writing: points, time, labels, team, sprint, links. If something didn't save, say the ticket exists, which value is missing, and the error.

## 5. What this tool cannot do

| The skill expects | Jira | What to do instead |
|---|---|---|
| Deleting a ticket | Possible, but never allowed here | Transition to the team's retired status |
| Removing an attachment | Not available through the connector | Ask the user to remove it in the browser |
| Reading a test-management app (AIO, Xray, Zephyr) | Not through the Jira connector | Read it in the browser if the user allows, or work from the story alone |
