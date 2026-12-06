# Updating tickets

## Normal update ("update ACM-412 …")

1. Read the current ticket.
2. Merge the change into the template; keep every other section word for word. If the old description doesn't follow the template, map its content into the sections and put anything that doesn't fit under the notes. Never drop content.
3. Preview the changes as before → after (description, labels, estimates, links), then wait for confirmation.
4. Apply. Labels usually replace the whole list: send the full combined list.
5. Status changes only when asked, and never as part of an update.

## Move or retire

Use for "move ACM-412 to the next sprint", "retire the stale ones", and the moves and retirements that backlog-grooming and sprint-reports hand over once the user has confirmed them.

1. **Read each ticket's current place:** sprint, column or status, and its links.
2. **Preview** `Ticket | Now | After | Why` for every ticket, plus `Other tickets affected` (a link that changes, a parent epic's progress). Wait for a yes; the user may confirm some by number.
3. **Retire** means moving to the profile's `retired_status`, with a comment saying why and linking what replaces it, if anything. Never delete, and never close a retired ticket as done.
4. **Apply, read each ticket back,** and report anything that didn't save.

## When the agreed behaviour changed

Use when comments, QA or a decision show that the story must now describe something different ("update ACM-412 to match what the platform does").

1. **Confirm it's agreed, not just built.** If the new behaviour comes only from what a developer did, ask whether it's accepted and who must agree. Don't update a story just because the build differs.
2. **Change only what's affected.** Rewrite the changed sections; leave the rest word for word.
3. **Scenarios:** removed ones are struck through with a reason, new ones take the next number, none are renumbered (`scenarios.md`).
4. **Change log** in the notes, newest first, above the "Done when" line:
   `Changed 2026-11-18: the email link was replaced by a redirect after sign-in. Reason: the platform doesn't send that email (QA comment). Agreed by: <name>.`
5. **Estimates:** if scope grew or shrank by a band or more, flag it under Gaps. Don't change the estimate without confirmation.
6. **Status:** if the ticket is done and needs new work, ask whether to reopen it or create a follow-up ticket (linked with Relates).
7. **Test cases:** if the story already has test cases, add to the change log line: `Test cases may need updating.` and list the changed scenario numbers. Don't edit the cases here; offer test-cases to redraft the affected ones.
8. **The source page:** if it still describes the old behaviour, say so after the update and offer to update it through page-writer (a draft, confirmed separately). Don't edit the docs tool in this flow.
9. **Preview** only the changed sections as before → after, plus the change log line. Wait for confirmation.

## Batch restyle (layout only)

Use when the user asks to restyle many existing tickets and the meaning stays exactly the same: same rules, numbers, scenarios, texts, estimates and links.

1. **Pilot:** the first ticket gets a full before → after preview. Once approved, it is the model for the rest.
2. **Ask for batch mode:** say how many tickets, the batch size (default 5), and what will and won't change. Wait for a yes.
3. **Each batch:** list the batch's tickets first, apply the edits, read each ticket back to check it saved, then report `Ticket | What changed | Check OK`.
4. **Stop on content:** a ticket needing a real content change (unclear rule, wrong scenario, missing text) is left out, listed under "Needs your review", and handled later with a full preview.
5. **Never in batch mode:** new tickets, status changes, links, estimates, or anything outside the agreed list.
