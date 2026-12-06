# Azure DevOps Boards

**Status:** beta — written from the documented work-item model, not run against a live account.

## 1. Connect

Needs an Azure DevOps connector (MCP). Offer `export.md` when there is none.

## 2. Resolve live

| Needed | How |
|---|---|
| Organization and project | The profile's `tickets_project` holds the project |
| Process template | Agile, Scrum or CMMI: it decides the work item types and states |
| Work item types | Agile: User Story, Bug, Task. Scrum: Product Backlog Item, Bug, Task |
| Area and iteration paths | Area replaces a board label; iteration is the sprint |
| Fields | Story Points (Agile) or Effort (Scrum); Original Estimate on tasks |

## 3. Do the job

| Job | How |
|---|---|
| Create | Work item of the resolved type, with title, description, area path, iteration path, tags, assignee |
| Update | Patch the fields that changed; keep the rest |
| Link | Work item link types: Predecessor/Successor for order, Related, Duplicate, Parent/Child |
| Comment | Discussion comment |
| Status | State transitions follow the process template |

## 4. Verify

Read the work item back: state, points or effort, iteration, area, tags, links.

## 5. What this tool cannot do

| The skill expects | Azure DevOps | What to do instead |
|---|---|---|
| Markdown descriptions | Description fields are HTML in most processes | Convert the template to simple HTML; keep the same headings and order |
| "Blocks" | Predecessor / Successor | Use those, and say in the preview which direction was used |
| One estimate on the story | Scrum puts Effort on the backlog item and Original Estimate on tasks | Put the time estimate in the description unless the team uses tasks |
