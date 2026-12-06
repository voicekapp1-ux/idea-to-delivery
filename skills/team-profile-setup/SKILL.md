---
name: team-profile-setup
description: Set up the Idea to Delivery toolkit - create or update the team profile its other skills read. Finds which tools are already connected, asks which jobs the team does and which tools they use, captures the template, estimates, roles, glossary and the conventions each job needs. Also writes an Idea to Delivery adapter for a ticket, docs, diagram or test tool that has none. Use for "set up Idea to Delivery", "set up my team profile", "update my team profile", "change the team profile settings", "add an adapter for my tool", or when another Idea to Delivery skill finds no team profile. Not for setting up Claude itself, other plugins, or a CRM or sales tool.
---

# Team profile setup

Writes the team profile every other skill reads. Done properly, nothing else should have to stop and ask the user a settings question later.

| When | Read |
|---|---|
| Always | `../../shared/team-profile.md` (where the profile lives, every field) |
| Adding a tool with no adapter | `../../adapters/README.md`, `../../adapters/_template.md` |

## When to run

- No profile found. Any skill that can't find one says so and points here.
- The team changes tool, template or process.
- The user asks to add their own tool.

## The rule that keeps this short

**Ask only what the team's jobs and way of working need.** A Kanban team is never asked about sprint length, and a team that doesn't write test cases never sees the importer question. Step 2 settles how the team works and which jobs it does; steps 5 and 6 ask only the questions those need; step 8 checks nothing was missed.

Group questions into as few rounds as possible, use a multiple-choice question where the session supports it, and offer a default for every question so the user can accept rather than decide.

## 1. Look before asking

**First, look for a profile that already exists**, in the places `../../shared/team-profile.md` lists. This decides which of two jobs setup is doing.

| Found | What setup does |
|---|---|
| A profile exists | **Update it. Never start over.** Read it, show it, and ask what has changed. Then ask only about fields that are blank or `ask when needed`. Skip every question it already answers |
| No profile | The full flow below |

Someone running setup a second time has settings worth keeping, and probably doesn't remember what they answered the first time. Making them redo the interview is how a toolkit loses a user.

**Never overwrite a file you haven't read.** Before writing to any path, check whether something is already there. If it is, read it, show a before → after, and wait for a yes. If the file is there but isn't a profile this toolkit wrote, say so and pick another name rather than replacing someone else's file.

**Then check the connectors** this session has, and say what you found in one line: "Atlassian is connected; nothing for diagrams yet." Never ask about something you can already see.

Nothing outside the profile is ever touched. Setup doesn't change other plugins or skills, doesn't alter the team's tools, and writes nothing to the tracker or the docs tool.

## 2. How the team works, its jobs and its tools (one round)

**Ask first how the team plans its work.** The answer shapes the rest of setup, so it opens the round.

| Question | Options |
|---|---|
| How does your team plan its work? | Scrum (sprints) · Kanban (continuous flow) · Scrumban (sprints, with WIP limits) · Not sure yet |
| Which of these will you use? | Analysis · Assumptions · Pages · Diagrams · Tickets · Test cases · Grooming · Delivery reports (sprint or flow) |
| Where do your tickets live? | Jira · Linear · Azure DevOps · GitHub Issues · ClickUp · Trello · Asana · monday.com · None yet (export) |
| Where do requirement pages live? | Confluence · Notion · Google Docs · SharePoint · OneDrive · None yet (export) |
| Diagrams? | draw.io · Confluence whiteboards · Miro · Figma (FigJam) · Mermaid · No preference |
| Test cases? | CSV / spreadsheet · AIO · Xray · TestRail · Zephyr · We don't write them |
| Where do requirements usually reach you from? | Email · Slack or Teams · Google Drive · SharePoint or OneDrive · Figma designs · A repo · Attachments and paste |

Offer what's connected first, and `export` as the honest last option. When a list is longer than a multiple-choice question can hold, offer what's connected and the most common ones, and let the user type any other. Skip the tool question for a job they didn't pick. A tool they name that isn't on the list goes to step 7.

The last question matters as much as the others: it's where analysis and tickets get their sources. A team whose specs arrive as email threads needs that connector as much as the tracker.

**What the first answer changes:**

| | Scrum | Kanban | Scrumban |
|---|---|---|---|
| Profile | `cadence: sprints` | `cadence: flow` | `cadence: sprints`, plus `wip_limits` |
| Asked later | Sprint length | WIP limits, the column that means started, how often they review and refill | Sprint length, WIP limits |
| Never asked | WIP limits | Sprint length | — |
| Estimates default | Points and time | None: items are right-sized instead | Points |
| New tickets go to | A sprint, or the backlog | The backlog or the ready column, never a sprint | A sprint, or the backlog |
| Grooming checks | Sprint load against delivery | WIP limits and the ready queue | Both |
| Reports | Sprint reports, capacity planning | Flow reports (throughput, cycle time, aging items), forecasts | Sprint reports, plus WIP and aging items |

**Not sure yet:** if the tracker shows sprints, propose Scrum; otherwise write `cadence: ask when needed` and the skills that need it ask at the time. Never guess it silently.

## 3. Connect what's missing

Now there is a list of tools the team actually needs. Go through it once and get each one connected, instead of discovering halfway through a task that something is missing.

Show where things stand, plainly:

```
Tickets     Jira            connected ✓
Pages       Confluence      connected ✓
Diagrams    draw.io         not connected
Sources     Google Drive    connected ✓
            Slack           not connected
```

For each one that isn't connected:

1. **Look for a connector for it.** Search the connector registry for the product by name and for the job it does ("draw.io", "diagrams"). If one exists, put it in front of the user so they can add it in one click.
2. **If there is no connector,** say so once and name what the team gets instead: the export fallback for tickets and pages, Mermaid for diagrams, a CSV for test cases. Nothing here is blocked by a missing connector; only the writing step changes.
3. **The user signs in themselves.** Setup can find the connector and show them where to add it; it cannot sign in for them, and it should never ask for a token or a password.

Don't stall on this. A tool the user wants to add later is recorded in the profile with `not connected yet`, and the skills use the fallback until it appears. Say which fallback each one is using, so nobody is surprised by a markdown file when they expected a ticket.

## 4. Fill in what the tools can tell you

With the ticket tool connected, resolve and confirm rather than ask: the project, its boards and how each one picks issues, the issue types, the estimate fields, and the statuses. Show what you found and ask only what's left ("I can see 3 boards: Payments, Mobile, Platform. Which do you work on?").

**Confirm the way of working from the tracker** instead of relying on the step 2 answer alone. A Jira board is typed Scrum or Kanban; Linear has cycles or not; Azure DevOps has iterations or not; a board with no sprints at all is flow. If it disagrees with the answer in step 2, show both and ask ("You said Scrum, but the Payments board is a Kanban board. Which should I use?").

From the statuses, ask one thing the tool can't tell you: **which status means retired** (the one that means "no longer valid", not "done"). Every skill needs it, because nothing here ever deletes a ticket.

Never write resolved IDs into the profile. They are looked up live each session.

## 5. How the team works (one round)

Everyone gets these:

| Ask | Default |
|---|---|
| The product's user roles | Ask for 3 to 6 |
| Terms with a fixed meaning, and terms people confuse | None |
| Spec language, and the UI language when it differs | English; same |
| A shared platform or core the product sits on | None |
| Who decides on platform, legal and technical questions | Roles are enough; names aren't needed |
| How you should be credited as the owner of pages and tickets | Their name or handle |

Then, by the way of working from step 2:

| Ask | Who | Default |
|---|---|---|
| How long is a sprint? | Scrum, Scrumban | 2 weeks |
| WIP limit per column, and which column means work has started | Kanban, Scrumban | Ask; "none yet" is a fine answer |
| How often do you review the numbers and refill the ready column? | Kanban | Every 2 weeks |

## 6. Per-job questions

Ask only the blocks for the jobs picked in step 2.

**Tickets**

| Ask | Default |
|---|---|
| Ticket template: the 8-section default, a lean 4-section one, or paste your own | `default-8` |
| Estimates: points and time, points only, t-shirt sizes, or none | Scrum: `points+time`. Kanban: `none` (right-sizing). Scrumban: `points` |
| Do the default estimate bands fit, or does the team use its own? | The default bands |

**Pages**

| Ask | Default |
|---|---|
| Where decisions are recorded, and how they are numbered | The docs tool, `DEC-001` |
| Source tags the team puts on rules | `[Contract]`, `[Legal]`, `[Docs]`, `[Decided n]` |
| A house page style to keep instead of the built-in templates | The built-in templates |

**Test cases**

| Ask | Default |
|---|---|
| Has the team confirmed their importer reads quoted fields correctly? | No → `strict` (no commas in fields) |
| Where cases are imported (folder or suite) | Ask; a path like `Payments->ACM-412` |
| Does a ticket or sub-task exist that asks QA to write the cases? If so, what is it called? | None |

**Grooming**

| Ask | Default |
|---|---|
| Does the team have its own Definition of Ready? | The built-in one (12 checks) |

**Delivery reports**

| Ask | Default |
|---|---|
| Who is on the team, by role and count (2 developers, 1 QA) | Ask; no names needed |

Sprint length and WIP limits were already asked in step 5. A Kanban team is never asked for a sprint length, and a Scrum team never for WIP limits.

## 7. A tool with no adapter

1. Check whether a connector for it exists; if not, say so and offer `export`.
2. Look at what the connector actually offers, and map its actions to the jobs: create an item, update it, link items, comment, list sprints or iterations, change status.
3. Write the adapter from `../../adapters/_template.md`, including the "what this tool cannot do" section, which is the part that matters.
4. Show it to the user before saving, and mark it beta until they have used it once.

## 8. Check nothing is missing

Before writing the profile, walk this table for the jobs the user picked. Anything still blank is asked for now, in one short round, not left for a skill to trip over later.

| Job | Fields it needs |
|---|---|
| Any | `team`, `roles`, `spec_language`, `ui_language`, `owner`, `escalate`, `sources`, `cadence`; then `sprint_length` (Scrum, Scrumban), `wip_limits` (Kanban, Scrumban), `review_cadence` (Kanban) |
| Analysis | `docs`, `glossary`, `platform`, `decision_log` |
| Assumptions | `platform`, `escalate` |
| Pages | `docs`, `docs_space`, `decision_log`, `source_tags`, `page_style` |
| Diagrams | `diagrams`, `roles` |
| Tickets | `tickets`, `tickets_project`, `tickets_boards`, `retired_status`, `template`, `estimates`, `estimate_bands` |
| Test cases | `tests`, `tests_quoting`, `tests_folder`, `qa_ticket`, `roles` |
| Grooming | `tickets`, `definition_of_ready`, `estimates` |
| Delivery reports | `tickets`, `team_shape`, `estimates` |

A field the user chose to leave open is written as `ask when needed`, so a later skill knows it was a choice and not an oversight.

## 9. Write the profile

1. Show the finished profile and ask for a yes.
2. Ask where to save it: this project's folder (settings for one product or repo) or the user's home folder, `~/.idea-to-delivery/team-profile.md` (settings that follow them everywhere). Never inside the plugin's own folder: that is a cache, and an update wipes it.
3. Write it, read it back, and give the path. For an update, show the before → after of the fields that changed, and leave the rest exactly as they were.
4. If nothing here can write a file, give the user the profile as a file or as text to save themselves, and say exactly where to put it.

## 10. One quick win

Don't end on a form. Offer the shortest useful thing straight away:

> Paste some notes, or point me at a document, and I'll draft a ticket you can look at. Nothing gets created until you say so.

Then hand over to the skill that fits: notes → story-writer, a document → requirements-analysis.

## Rules

- **Ask in rounds, not one question at a time.** A long interview is the fastest way to lose someone.
- **Never invent a setting.** An unanswered field is written as `ask when needed`, never guessed.
- **No secrets in the profile:** no tokens, no passwords, no connection strings. Setup finds connectors and shows the user where to add them; the user signs in.
- **A missing connector is never a blocker.** Record it, name the fallback, carry on.
- **Changing an existing profile** shows a before → after and needs a yes, like any other write.
