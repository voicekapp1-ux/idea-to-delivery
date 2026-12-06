# Trello

Cards on a Trello board, through Atlassian's Trello MCP server.

**Status:** beta — written from Trello's documentation, not run against a live account.

## 1. Connect

Needs the Trello MCP server (`https://mcp.trello.com/v1`). This is not the Atlassian (Jira/Confluence) connector. Tool names aren't published: read them from the loaded tools. No connector → offer `export.md`.

## 2. Resolve live

| Needed | How |
|---|---|
| Board | The profile's `tickets_project` or `tickets_boards`; find it by name |
| Lists | The board's lists are its columns and statuses |
| Labels | Read the board's labels; the connector can't create new ones yet |
| Custom fields | Read the board's fields (Standard plan and above) |
| People | Board members |

## 3. Do the job

| Job | How |
|---|---|
| Create | Card in the backlog list: name, description (markdown), labels, members |
| Update | Update the card; description is markdown, so the template survives |
| Link | Attach the other card's URL as a web link, with a line saying what it means |
| Comment | Comment on the card |
| Status | Move the card to another list |

## 4. Verify

Read the card back: list, labels, custom fields, attachments, description. Card position in the list is the rank.

## 5. What this tool cannot do

| The skill expects | Trello | What to do instead |
|---|---|---|
| Story points and time estimate | None built in | Two number custom fields if the team has them; otherwise a line in the description |
| Sprints | None | A list or label per sprint, as the team does it; ask once and offer to record it in the profile, with the user's yes |
| Blocks, relates, duplicate | No link types | Web link attachment to the other card, plus a checklist item "Blocked by: …" for blocks (Trello's own advice) |
| Retired status | No statuses, only lists | Move to a "No Longer Valid" list if the board has one; archive only if the team does. The connector can't delete |
| Epic or parent | None built in | A parent card with a checklist linking each child card |
| Boards picking by filter | A card lives on one board | Create it on the board named; labels for sub-groups |
| Power-Ups (points, dependencies, epics) | Not reachable through the connector | Say the value was not set |
| Web link to a page | Web link attachment | Use it |
