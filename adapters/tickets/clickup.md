# ClickUp

Tasks in ClickUp lists, through ClickUp's MCP connector.

**Status:** beta — written from ClickUp's documentation, not run against a live account.

## 1. Connect

Needs the ClickUp connector (MCP, `clickup_*` tools). Load the tools below in one call. Extra operations (task types, statuses, archive) go through `clickup_get_operators` then `clickup_execute_operator`. No connector → offer `export.md`.

## 2. Resolve live

| Needed | How |
|---|---|
| Space, folder, list | `clickup_get_workspace_hierarchy`; a list by name with `clickup_get_list`. The profile's `tickets_project` holds the space |
| Board | A view on a list; `clickup_filter_tasks` with `view_id` returns what it shows |
| Statuses | Per list: `clickup_get_list`, or `clickup_get_task` with `expand_statuses` |
| Custom fields, task types | `clickup_get_custom_fields`; task types via operator `task_type.list` |
| People | `clickup_find_member_by_name` |

## 3. Do the job

| Job | Call | Notes |
|---|---|---|
| Create | `clickup_create_task` | `list_id`, name, `markdown_description`, `task_type`, tags, `time_estimate` (minutes), `custom_fields`, `parent` |
| Update | `clickup_update_task` | Read first; send only what changes |
| Blocks | `clickup_add_task_dependency` | `waiting_on` or `blocking` |
| Relates | `clickup_add_task_link` | No direction, no type |
| Comment | `clickup_create_comment` | Markdown |
| Status | `clickup_update_task` `status` | Must exist in the task's list |
| Sprint | `clickup_add_task_to_list` (sprint list) or `clickup_move_task` | Sprints ClickApp: each sprint is a list in a sprint folder |

## 4. Verify

`clickup_get_task` with `include: ["custom_fields","dependencies","linked_tasks","description"]`: status, estimate, fields, links, parent, list.

## 5. What this tool cannot do

| The skill expects | ClickUp | What to do instead |
|---|---|---|
| Story points | Sprint Points ClickApp is not in the connector's create or update | Use a number custom field if the team has one; otherwise say points were not set and ask the user to add them |
| Time estimate | Native `time_estimate`, in minutes | Convert `4h` to `240` |
| Sprints | Only with the Sprints ClickApp; sprints can't be created here | No ClickApp → backlog, and record the sprint as text |
| Duplicate link | No type; `clickup_merge_tasks` deletes the sources | Never merge. Relate, comment, then retire one |
| Retired status | Only if the list has one (e.g. "No Longer Valid") | Use it; else ask. Never `clickup_delete_task` |
| Epic | Subtasks via `parent`, or an "Epic" task type | A parent moves the task into the parent's list: say so in the preview |
| Web link to a page | No remote links | Body under Sources, or a URL custom field |
| Backlog rank order | Manual order not exposed (check live) | Read through the board's `view_id`; say if order is unknown |
