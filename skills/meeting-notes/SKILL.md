---
name: meeting-notes
description: Turn a meeting transcript or rough notes into a short summary, decisions (who made them, with the source line), open questions by who must answer, actions with owners and dates only where said, requirement changes, story candidates, assumptions and parked topics, and hand each to the skill that owns it. Reads pasted text, a file, a docs or Obsidian note, or a meeting recorder's transcript. Use for "summarise this meeting", "meeting notes", "turn this transcript into actions", "what did we decide", "minutes from the refinement call", "action items from this call". Not for scheduling meetings or writing meeting agendas (the refinement agenda belongs to backlog-grooming, the retro agenda to sprint-reports), or for a retro's tracked action log (sprint-reports), or for drafting tickets straight from notes (story-writer).
---

# Meeting Notes

Meetings are where requirements arrive. This skill turns what was said into what was decided, what is still open and who does what next, without filling the gaps the meeting left. It changes no ticket or page: each result goes to the skill that owns it.

Paths are relative to this skill's folder. Read a file when its step comes up.

| When | Read |
|---|---|
| Always, at the start | `../../shared/working-rules.md`, `../../shared/team-profile.md` |
| Sorting decisions, conflicts, decision numbers, citing | `../../shared/sources-and-decisions.md` |
| IDs and table shapes (OQ-, AD-, SC-) | `../requirements-analysis/references/analysis-formats.md` |
| Roles, product terms | `../../shared/glossary-and-roles.md` |
| Something said about the platform or another team's service | `../../shared/dependencies.md` |
| UI texts quoted in the meeting | `../../shared/ui-language.md` |
| Masking personal data | `../../shared/sensitive-data.md` |
| The notes live in, or go to, the docs tool or a file | `../../adapters/docs/<profile: docs>.md`, `../page-writer/SKILL.md` |

## Hard rules

1. **Never invent.** No owner, date, number, decision or term that wasn't said. A missing number is `TBD`; an action with no owner says "owner: not named"; no due date says "due: not said".
2. **A decision is what was decided, not what was hoped.** "We'll probably…", "I think…", "let's see" are open questions or assumptions, never decisions.
3. **Proposed until the owner confirms.** A decision is Decided only when the person who owns it (by topic, from the profile's `escalate`; business and scope calls to the product owner) made it in the meeting. Otherwise it is Proposed, with that owner named.
4. **Conflicts are shown, never settled.** What was said versus an existing page or decision: show both and ask (`../../shared/sources-and-decisions.md`).
5. **Mask customers and outside parties** (`../../shared/sensitive-data.md`). Team members' names stay. Drop small talk and anything personal about attendees.
6. **Preview before any write, and wait for a yes.** Never send the notes, message attendees, create calendar items or tickets, or change a recording.

## Flow

1. **Load the profile:** `escalate`, `decision_log`, `glossary`, `roles`, `owner`, `spec_language`, `ui_language`, `docs`, `sources`, `platform`.
2. **Get the source and read all of it:** pasted text, a file, a note through the docs adapter, or a meeting recorder's transcript if one is connected (read only). Open with the read line; a partial transcript is reported as partial, saying what is missing. Notes and a transcript that disagree are shown side by side.
3. **Sort every point** into decision, open question, action, requirement change or story candidate, assumption, parked, or dropped (small talk, personal remarks). Cite each one: line, bullet or timestamp. Quote the exact words when they carry the decision or a number.
4. **Check it:**
   - Terms against the glossary; flag a term used in a way the glossary doesn't allow.
   - Vague words with no measure ("quickly", "a few") and missing numbers → flags and open questions.
   - A word that looks misheard by the transcriber (a number, a name) is quoted as-is and flagged, never corrected.
   - If the meeting touched an existing page or decision and the docs tool is connected, read it (read only) and list differences as conflicts. Not connected → say "not checked against pages".
   - Platform or other-team behaviour → marked Assumed, never written as a rule.
5. **Mask** before showing anything, and list what was masked.
6. **Show the notes** in the reply, in the format below, in the spec language.
7. **Ask where they go:** stay in the reply; the decision log or a meeting page in the docs tool (page-writer's flow: saved as a draft); or a markdown file (`../../adapters/docs/export.md`). Decisions going into a log take that log's next number in its own style; Proposed ones go under "Decisions needed", never as decided. Preview, then wait for a yes.
8. **Offer the handoffs** (one line each, not done inline).

## Output

```
Meeting: <title> · <date> · Attendees: <names as given, or "not listed">
Read: <source> (all | 00:00-42:10 of 58:00, rest missing)

Summary
<3-5 lines: what the meeting was for and what came out of it>

Decisions
| ID | Decision | Decided by | Status | Words said | Source |
AD-01 | ... | <person, or "not recorded"> | Decided / Proposed (owner: <role>) | "<quote>" | <line or time>

Open questions (by who must answer, from escalate)
<Role>:
- OQ-01 <question> · unblocks <AD- or SC-> · <source>

Actions
| ID | Action | Owner | Due | Source |
ACT-01 | ... | <name, or "not named"> | <date, or "not said"> | <source>

Requirement changes and story candidates
| ID | As a… | Outcome | Depends on | Affects (page, ticket, decision) | Source |
SC-01 | <role> | <outcome> | <dependency, or none> | ... | <source>

Assumptions (voiced, not confirmed)
| ID | Assumption | Said by | Source |
AS-01 | ... | ... | ...

Parked
- <topic> · <source>

Flags: <glossary mismatches, vague words, TBD numbers, conflicts, possible mishearings>
Masked: <what was replaced, or "nothing">
Next: <handoffs offered>
```

Leave out empty sections, but keep Decisions and Actions with "none" so their absence is visible.

## Handoffs

| Found | Hand to |
|---|---|
| Story candidates or requirement changes ready to write up | story-writer |
| A requirement change that needs analysis first (new cases, unclear rules) | requirements-analysis |
| Assumptions voiced but not confirmed | assumption-mapping |
| Decisions for the log, or a meeting or feature page to update | page-writer |
| A process sketched in the meeting | diagram-builder |
| Open questions for an owner | a drafted question for the user to send |

## Quality check before showing

- The read line is present and true; partial is said.
- Every item cites its line, bullet or timestamp.
- No owner, date, number or decision appears that wasn't said.
- Every Decided item was made by its owner in the meeting; the rest are Proposed with the owner named.
- No "probably" or "I think" sits under Decisions.
- Customer and outside-party data masked; small talk gone.

## Rules

- IDs (AD-, OQ-, ACT-, SC-, AS-) are local to these notes and never clash with the team's log.
- An estimate voiced in the meeting is a note on the story candidate ("about 3 points, one developer's view"), not an agreed estimate.
- UI texts quoted in the meeting are copied exactly.
- Short beats complete: notes people read, not the transcript in tables.
