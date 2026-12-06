# monday.com

Items on monday.com work management boards, through monday.com's MCP server.

**Status:** beta — written from monday.com's documentation, not run against a live account.

## 1. Connect

Needs the monday.com MCP server. `all_monday_api` runs any GraphQL call the named tools don't cover. No connector → offer `export.md`.

## 2. Resolve live

| Needed | How |
|---|---|
| Board | `search` or `get_user_context`. The profile's `tickets_project` holds the board |
| Columns, groups | `get_board_info`: column ids, types and status labels differ per board |
| Sprints | Only on monday dev: `get_monday_dev_sprints_boards`, `get_sprints_metadata` |
| People | `list_users_and_teams` |

## 3. Do the job

| Job | How |
|---|---|
| Create | `create_item`: name, group, column values. Subitem: `create_item` with a parent |
| Update | `change_item_column_values`; columnValues is JSON keyed by column id |
| Blocks | The board's Dependency column, if it has one |
| Comment | `create_update` |
| Status | Set the status column's label |

## 4. Verify

`get_board_items_page` for the item: every column set, group, subitems. History: `get_board_activity`.

## 5. What this tool cannot do

| The skill expects | monday.com | What to do instead |
|---|---|---|
| Description with the 8 sections | No description field; long text holds 2,000 plain characters | The full template as the first update (rich text), or an item doc (`create_doc`). Say where it went |
| Story points and time estimate | No estimate fields; Time Tracking logs actual time | Two numbers columns, if the board has them |
| Sprints | Work management has none | A group or column per sprint, as the board does it; monday dev only for real sprints |
| Relates, duplicate | No link types | A connect-boards column if present; else mention it in an update |
| Retired status | A status label | Use the team's label (e.g. "No Longer Valid"); never add one unasked. Never delete; archive only if the team does |
| Epic | Subitems sit on a separate board with their own columns | Connect to an epics board, or a group |
| Boards picking by filter | An item lives on one board and group | Create it on the board named; views only filter |
| Web link to a page | Link column | Use it if the board has one; else the update |
