# Several tickets from a document

Use when the user shares a PRD, a page, meeting notes, an email thread or a long requirements list and asks for tickets, and when the user accepts a split.

1. **Read the source.** Attached files and pasted text directly; a page or drive file through its connector. A document that has been replaced by a page is not a source (`../../../shared/sources-and-decisions.md`). If a link can't be opened, ask the user to paste or attach the content.
2. **Shared settings, asked once:** board(s), sprint or backlog, parent epic, default assignee and issue type. Individual tickets can override them.
3. **Split into tickets.** One ticket per user-facing outcome that can be built and tested on its own (`splitting.md`). Keep the document's wording and order. Don't add stories the document doesn't support; its open questions become TBD or notes, not new requirements.
4. **Checklist.** Show the planned tickets as `# | Story | Status (pending / drafted / created <KEY> / skipped)`. Keep it updated after every ticket (use the task list when available). Show the final checklist at the end.
5. **Questions first, per story.** Before drafting each story, list what the source doesn't answer for it: missing rules or numbers, unclear roles, dependency assumptions, conflicts with decisions. Number them and give a recommended answer where there's a sensible default. The user answers, accepts the recommendation, or says "TBD". No open questions → say so in one line and draft.
   - **Pace:** by default one story at a time (questions → draft → preview → create). If the user prefers, collect all the questions up front, then draft all.
6. **Draft each ticket** with the full template; run the estimate, sensitive-data and quality checks on each.
7. **Dependencies:** where one ticket needs another, plan the link (`links.md`).
8. **Preview in two parts:**
   - Summary table: `# | Type | Summary | Board | Estimate | Links | Flags` (flags = TBDs, quality notes, split warnings, possible duplicates, assumptions).
   - Each ticket's full preview, numbered the same. For more than 8 tickets, show the table plus the first 8 previews, and offer the rest before asking for confirmation.
9. **Confirm.** All, some by number, or changes by number ("change 3 to 5 points, drop 6"). Apply changes and show the updated table before creating.
10. **Create in order,** one at a time (create, estimates, verify). Add all links after every ticket exists. If one fails, continue and report it at the end. Never recreate a ticket that already succeeded.
11. **Report** a final table `# | Key | Summary | Board | Estimate | Links | Status`, with a link per key, anything that failed to save, and every question still TBD. Offer to add the TBD questions to the team's open-points page; don't add them without confirmation.
