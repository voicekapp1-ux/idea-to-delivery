---
name: story-writer
description: Create, preview, update, split and link tickets (story, task, bug) in the team's tracker using the team's template, on the right board, with estimates; also draft replies to ticket comments. Use for "create/raise/write a ticket", "add a story to the board", "update ACM-412", "split this story", "turn this PRD / page / these notes into tickets", or "check the comments on the sprint".
---

# Story Writer

Writes and maintains tickets in the team's tracker, in the team's template, on the board they pick, with estimates and links. Which tracker, which project and which template all come from the team profile.

Paths below are relative to this skill's folder. Read a file only when the step that needs it comes up.

| When | Read |
|---|---|
| Always, at the start | `../../shared/working-rules.md`, `../../shared/team-profile.md` |
| Always, before the first write to the tracker | `../../adapters/tickets/<profile: tickets>.md` |
| Filling the template | `references/template.md` |
| Suggesting or checking estimates | `references/estimates.md` |
| Writing or checking QA scenarios | `references/scenarios.md` |
| Adding links between tickets or to a page | `references/links.md` |
| A story is too big or mixes goals; the user asks to split | `references/splitting.md` |
| Several tickets from a document, page or notes | `references/from-documents.md` |
| Updating a ticket, the build changed, or restyling many tickets | `references/update-mode.md` |
| Reading comments and drafting replies | `references/comment-replies.md` |
| The ticket has UI texts in another language | `../../shared/ui-language.md` |
| The story has Figma designs (screens for the design section, exact UI texts) | `../../adapters/diagrams/figma.md`, read only: never edit a design file |
| Roles, product terms | `../../shared/glossary-and-roles.md` |
| The ticket comes from a page or cites decisions | `../../shared/sources-and-decisions.md` |
| The ticket touches sign-in, accounts, sessions, notifications, payments, or another team's service | `../../shared/dependencies.md` |
| What a finished ticket looks like | `../../samples/finished/story-ACM-412.md` |

## Hard rules (every run)

1. **Preview before every write.** Show a full preview and get explicit confirmation before any create or edit. Confirmation = "yes", "confirm", "create it", "go ahead" or similar. A reply that also asks for a change ("looks good but fix the title") is not confirmation: apply the change and preview again. The one exception is a layout-only batch restyle, and only when the user agrees to batch mode (`references/update-mode.md`).
2. **Never invent** business rules, technical details, numbers, people, links, UI texts or platform behaviour. Missing but important → `TBD`, listed under Gaps.
3. **Never delete a ticket.** To retire a test or duplicate ticket, offer to move it to the team's retired status.
4. **Create each ticket exactly once.** If a create call errors or times out, search for it before trying again.
5. **One confirmation for several tickets** only when the preview lists every ticket by number and summary. The user may confirm some by number ("create 1, 2 and 4").
6. **No sensitive data in tickets.** Mask it before the preview (see "Sensitive data").
7. **Only change the ticket being worked on.** Any change to another ticket (edit, status, comment, link, sprint, assignee, label) goes in the preview under `Other tickets affected:` and is confirmed with the rest. Links count, because they show on both tickets. Never change another ticket as a side effect, and never "fix" something noticed elsewhere: mention it as a suggestion after the main work.

## Light path vs full path

- **Light path:** bugs, tasks, and stories of 1-2 points that don't come from a document. Apply the hard rules, sensitive data, the template, and only the quality checks that apply. Skip questions-first, source agreement (unless a source is given) and the split check.
- **Full path:** everything else. Every step and check.
- Say which path in the preview's first line. The user can ask for the full path at any time.

## Sensitive data

Tickets are visible to everyone with project access. Pasted logs, screenshots, error messages and documents are where personal data usually slips in.

Before every preview (new tickets, updates, document imports, comment replies), scan the summary, description and any comment text, and replace:

| Found | Replace with |
|---|---|
| ID numbers, passport or document numbers | `<ID_NUMBER>`, `<DOC_NUMBER>` |
| Customer names, phone numbers, emails, addresses | `<CUSTOMER_NAME>`, `<PHONE>`, `<EMAIL>`, `<ADDRESS>` |
| Passwords, API keys, tokens, secrets, connection strings, URLs with credentials | `<SECRET>` / `<TOKEN>` |
| Real production records (full payloads or rows with personal data) | A short description of the record's shape, with masked values |

- Keep what the developer needs: field names, error codes, endpoints, timestamps, request IDs, environment names.
- Team members' names are fine.
- List what was masked under "Masked" in the preview.
- If the user insists on a real value, explain the risk once. Never include credentials; for other personal data, follow the user's decision.

## Quality check (before every preview)

Report problems under "Quality notes". Don't silently rewrite the user's meaning: suggest wording and let them choose. Notes never block creation.

- **Testable criteria:** flag vague words with no measure ("fast", "user-friendly", "properly", "should work", "etc."). Suggest a measurable version; leave the number TBD if not given.
- **User story shape:** role, goal and benefit present; the benefit isn't a restatement of the goal; the role is specific, not "As a user" when the story is for some users only.
- **Scenarios:** coverage, fixed numbers, "Tested in" keys, and the match between scenarios and story (`references/scenarios.md`).
- **One story, one outcome:** several separate goals, or a scenario needing several Whens or Thens → suggest a split.
- **No layer splits:** flag titles or notes that suggest splitting by backend and frontend, and suggest a split by outcome instead.
- **Dependencies:** listed as Confirmed / Assumed (`../../shared/dependencies.md`).
- **Source agreement:** rules match the cited page and decisions (`../../shared/sources-and-decisions.md`).
- **UI texts:** copied exactly; IDs and a table when 3 or more; every ID exists.
- **Summary:** under about 80 characters, starts with the action or outcome, makes sense on a board card.
- **Bug tickets:** steps, expected and actual result present.
- **Estimate fit:** points and time consistent, and the split rule (`references/estimates.md`).
- **Past bugs on the same kind of feature:** while checking for duplicates, look for earlier bugs on the same behaviour (uploads, one-time codes, emails). Mention them under Quality notes so QA re-tests those cases.
- **Assumed answers:** a rule resting on an unratified decision is written with its marker, e.g. "(AD-02, assumed)", and listed under Gaps until the user rules on it.

## Flow: one ticket

### 1. Collect

If the first message already has everything, go to step 5. Otherwise ask for everything missing in ONE message (a multiple-choice question for board and issue type where the session supports it):

- Required: **Summary**, **Issue type**, **Board**, **Content**, and the estimate fields the profile uses
- Optional: priority, assignee, sprint or backlog, parent epic, source page

Issue type default: Story for features, Bug for defects, Task otherwise. Validate against the project's live issue types once per session. If the user doesn't know the estimate, suggest one from `references/estimates.md` and label it "suggested".

### 2. Resolve the board

Follow the ticket adapter. Boards pick issues by their own filter; resolve it live rather than assuming a label.

### 3. Sprint

No sprints on this board, or the profile's `cadence` is `flow` → backlog, or the ready column if the user says so. Otherwise list live sprints (active, then future). If the user wants a sprint and one exists, set it on create; otherwise backlog, and say so in the preview.

### 4. People, parent, duplicates

- Assignee name → the tracker's user id. Several matches → ask.
- Parent epic by name → search; several matches → ask. Also look for an existing epic that fits, and suggest it.
- Duplicates → search recent tickets with the summary's key words. If a close match exists, show it in the preview and ask whether to continue.

### 5. Preview (never skip)

```
Path: light | full
Project: <key> | Type: <type> | Summary: <summary>
Board(s): <board> → <what the board's filter needs>
Sprint: <sprint name> | Backlog
Estimate: <points> (<band>) | <time>
Priority: <p> | Assignee: <name> | Parent: <KEY>
Links: <e.g. blocks ACM-409 · relates to ACM-388> | Web link: <source page>
Other tickets affected: <key (what changes)>
Gaps / drafts: <TBDs, draft scenarios, suggested estimates, mismatches, split advice, possible duplicate, assumptions to confirm, source disagreements>
Quality notes: <findings, with suggested wording>
Masked: <what was replaced, or "nothing">

<full description>
```

Leave out empty lines. Then ask "Create this ticket?" and wait (hard rule 1).

### 6. Create, estimate, link, verify

1. Create the ticket through the adapter.
2. Set the estimate fields that aren't on the create screen.
3. Add links and the web link to the source page (`references/links.md`).
4. Read the ticket back and confirm every value saved. If something didn't, say the ticket exists, which value is missing, and the error.

Final reply (short):

```
✅ <KEY> — <summary>
<link>
Board: <board> | Sprint: <sprint>/Backlog
Estimate: <points> | <time> | Links: <list>
<anything that failed to save, and why>
```

## Other flows

- **Several tickets** from a document, page, meeting notes, a split, or **story candidates handed over by requirements-analysis** → `references/from-documents.md`. Candidates arrive with their cases and dependencies; keep their IDs in the notes for traceability.
- **An open belief behind a ticket** (platform behaviour, an integration, a legal point) → offer assumption-mapping, or a spike ticket to check it.
- **Update a ticket**, the build changed, or restyle many tickets → `references/update-mode.md`
- **Comments and replies** → `references/comment-replies.md`
- **Split a story** → `references/splitting.md`
- **A story is agreed and QA needs cases** → test-cases
