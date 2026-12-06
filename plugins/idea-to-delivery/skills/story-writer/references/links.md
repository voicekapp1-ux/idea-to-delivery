# Links

Dependencies are real links in the tracker, not just text. The link shows that a dependency exists; one line in the notes says why ("Needs the token from ACM-409 first").

## Link types

| Situation | Link | Direction |
|---|---|---|
| B can't start or finish until A is done | **Blocks** | A (the blocker) blocks B |
| Same area or shared rules, no order | **Relates** | either way |
| A story split from a bigger one | The tracker's **split** or parent link | original → new story |
| The duplicate check finds the same work | **Duplicate** | only after the user confirms |

The adapter says what each is called in this tracker and how to create it.

## Rules

- **Only link what's clear.** Link when the source says so or the order is obvious. If it's a guess, list it under Gaps as "possible link" and let the user decide.
- **Other tickets:** a link shows on both tickets, so it goes under `Other tickets affected:` in the preview (hard rule 7).
- **Several tickets:** create every ticket first, then add the links, so every key exists.
- **Tested elsewhere:** a scenario marked "➜ Tested in <KEY>" gets a Relates link to that ticket.
- **Order check:** a ticket that must come first must not sit in a later sprint than the one that needs it. Flag it.
- If a link fails, the ticket still exists: report which link is missing and why.

## Web link to the source page

When the ticket comes from a page:

1. Check the existing web links first; the same link added twice usually shows twice and often can't be removed through a connector.
2. Add the page URL and title as a web link.
3. Keep the `Source:` line in the notes as well (`../../../shared/sources-and-decisions.md`).
