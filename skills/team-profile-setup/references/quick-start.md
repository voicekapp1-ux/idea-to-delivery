# Quick start: the cheat sheet and the guide file

Both are built from the saved profile, never from memory of the conversation, so they always match it.

## The cheat sheet (always, on screen)

Shown after every save, and whenever the user says "show my setup". One line, then a table, then two lines.

```
✅ You're set up. Your profile is saved at <path>.

| You set up | So you can say |
|---|---|
| <icon> <job>: <tool and the setting that matters> | "<request>" · "<request>" |
…

Not connected yet: <tool> (you get <fallback> until it is).
Change anything with "update my team profile"; see this again with "show my setup".
```

- **One row per job the team picked**, in the order below; leave out jobs they didn't pick.
- **The middle column names their real setup**: the tool, whether it's connected, and the one setting that changes behaviour (the board, Scrum or Kanban, the test tool).
- **Requests use their own names**: their project key for ticket examples (`ACM-123`), their docs tool, their board. A made-up example key is marked as an example the first time it appears.
- **The "Not connected yet" line** appears only when something is, naming the fallback, so nobody is surprised by a file where they expected a ticket.

### What each job lets them say

| Job | Icon | Requests (pick two; use the cadence's version where there are two) |
|---|---|---|
| Analysis | 🔍 | "Run a gap analysis on <document>" · "Write the requirements spec for <feature>" · "Summarise this meeting and list the actions" |
| Assumptions | 🎯 | "What are we assuming with <feature>?" · "De-risk this before we build" |
| Pages | 📄 | "Make a page for this in <docs tool>" · "Add a decision to the log" |
| Diagrams | 🗺️ | "Draw the <process> flow" · "Make a swimlane for <process>" |
| Tickets | 🎫 | "Draft a ticket from these notes" · "Split <KEY>" · "Update <KEY>" |
| Test cases | ✅ | "Write the test cases for <KEY>" · "Convert these test cases" |
| Grooming | 🧹 | Scrum: "What's sprint-ready?" · Kanban: "What's ready to pull?" · Both: "Prepare refinement" |
| Delivery reports | 📊 | Scrum: "How did the sprint go?" · "Write the release notes for this sprint". Kanban: "Flow report" · "Release notes for everything done since <date>" |

## The guide file (only when the user says yes)

A one-page copy of the cheat sheet they can keep, saved **in the same folder as the profile**, as `idea-to-delivery-guide.md`. Never on the Desktop or anywhere else: it belongs next to the settings it describes.

Its first line marks it as generated, so setup knows it may refresh it:

```
<!-- Written by Idea to Delivery setup from team-profile.md. Regenerated when the profile changes; edit the profile, not this file. -->
```

Then, in this order:

1. **# Idea to Delivery: <team>**, and the date it was written.
2. **Your setup**: the cheat sheet table above, and the "Not connected yet" line if any.
3. **How it works with you**, in five lines: every change is previewed and waits for a yes; nothing is invented (unknowns become `TBD`); nothing is deleted, only retired; personal data is masked; decisions go to their owner.
4. **Where things are**: the profile's path; "update my team profile" to change it; "show my setup" to see this again.
5. **To try it on invented data**: the plugin's `samples/` folder, in one line.

Keep it to one screen. It is a reminder, not a manual.

### Refreshing it

- When the profile changes and a guide sits next to it, the review lists it as one of the files that will change ("The guide will be refreshed to match"), so the same yes covers both.
- **Only refresh a file that carries the first-line marker.** If `idea-to-delivery-guide.md` exists without it, someone else wrote it: say so, leave it alone, and offer a different name.
