---
name: team-profile-setup
description: Set up the Idea to Delivery toolkit - create or update the team profile its other skills read, through a short card-by-card onboarding. Finds which tools are already connected, asks how the team works (Scrum, Kanban, Scrumban), which jobs it does and which tools it uses, captures the template, estimates, roles, glossary and the conventions each job needs. Also writes an Idea to Delivery adapter for a ticket, docs, diagram or test tool that has none. Use for "set up Idea to Delivery", "set up my team profile", "update my team profile", "change the team profile settings", "add an adapter for my tool", "show my setup", or when another Idea to Delivery skill finds no team profile. Not for setting up Claude itself, other plugins, or a CRM or sales tool.
---

# Team profile setup

Writes the team profile every other skill reads, through a short onboarding: a welcome, six numbered steps, a review, a cheat sheet of what the user can now ask for, and a first win. Done properly, nothing else should have to stop and ask the user a settings question later.

| When | Read |
|---|---|
| Always | `../../shared/team-profile.md` (where the profile lives, every field) |
| The user wants to try the samples first | `../../samples/README.md` |
| Showing the cheat sheet, or writing the guide file | `references/quick-start.md` |
| Adding a tool with no adapter | `../../adapters/README.md`, `../../adapters/_template.md` |

## When to run

- No profile found. Any skill that can't find one says so and points here.
- The team changes tool, template or process.
- The user asks to add their own tool.

## How the cards work

The onboarding is a run of **cards**: one multiple-choice call each (in Claude Code and the Claude apps, the `AskUserQuestion` tool). The rules below keep every card readable on its own, because the user may see only the card and not the text around it.

- **Up to 4 questions per card, 2 to 4 options per question.** The app adds "Other" for anything else, so never add one yourself. Use multi-select where several answers can be true (jobs, sources).
- **Every question has a short header chip** (12 characters or fewer: `How you work`, `Tickets`, `Review`) and **starts with the progress**: `Step 2 of 6 · Where do your tickets live?`. Fix the total after step 1, once the jobs are known; a step with nothing to ask is skipped and the total already leaves it out.
- **The recommended option comes first**, labelled `(Recommended)`, so accepting the defaults is one click per question. Its description says in a few words what it means.
- **Before each card, one or two lines of plain text**: what this step decides, and why it matters. Never a wall of text.
- **Never ask what you can already see.** A connected tool is listed first and its description says `Connected`.
- **Long lists:** when a job has more tools than a card can hold, offer up to three (connected ones first, then the most common) plus the fallback, and name the other supported tools in the last option's description so the user knows to type one under Other.
- **Words are not cards.** Roles, terms, names, a folder path: anything only the user can type goes in one short text message, with an example they can copy and edit.
- **No card tool** (a plain terminal, a non-interactive run): ask the same steps, in the same order, as numbered text questions with numbered options and the recommended one marked; the user answers like `1, 3`. Same defaults, same progress line.

## The flow

| Card | Asks | Skipped when |
|---|---|---|
| 👋 Welcome | Start, try the samples first, or not now | Never; becomes "Welcome back" when a profile exists |
| 1 · How you work and your jobs | Scrum, Kanban or Scrumban; which jobs | — |
| 2 · Your tools | One question per tool the jobs need | Every job picked works without a tool |
| 3 · Sources and connections | Where requirements arrive; connect what's missing; confirm what the tracker shows | — |
| 4 · Your team | Roles and terms (text), languages, decision owners | — |
| 5 · The details | Recommended settings, or choose each | Nothing left to decide |
| 6 · Review | Save here, save for all projects, or change something; and whether to keep a guide file | — |
| ✅ Cheat sheet | What they set up, and what they can now say, on screen | — |
| 🚀 First win | Draft a ticket, analyse a document, try the samples, or done | — |

**Ask only what the team's jobs and way of working need.** A Kanban team is never asked about sprint length, and a team that doesn't write test cases never sees the importer question.

## 0. Look before asking (no card)

**First, look for a profile that already exists**, in the places `../../shared/team-profile.md` lists. This decides which of two jobs setup is doing.

| Found | What setup does |
|---|---|
| A profile exists | **Update it. Never start over.** Open with the Welcome back card, then show only the cards for what changes and for fields that are blank or `ask when needed` |
| No profile | The full flow |

Someone running setup a second time has settings worth keeping, and probably doesn't remember what they answered the first time. Making them redo the interview is how a toolkit loses a user.

**Never overwrite a file you haven't read.** Before writing to any path, check whether something is already there. If it is, read it, show a before → after, and wait for a yes. If the file is there but isn't a profile this toolkit wrote, say so and pick another name rather than replacing someone else's file.

**Then check the connectors** this session has, so the cards can mark them as connected.

Nothing outside the profile is ever touched. Setup doesn't change other plugins or skills, doesn't alter the team's tools, and writes nothing to the tracker or the docs tool.

## 👋 Welcome

Three short lines first: setup writes one file, the team profile, which every other skill reads; it takes about five minutes, in up to six short steps; nothing is saved until the user approves the summary at the end.

| Header | Question | Options |
|---|---|---|
| `Welcome` | Set up Idea to Delivery for your team now? | **Start setup (Recommended)**: about 5 minutes, nothing saved until you approve · **Try the samples first**: see it work on an invented team, with nothing connected · **Not now** |

- **Try the samples first** → explain `../../samples/README.md` in three lines (copy four files into an empty folder, paste a request), and offer setup again when they're done.
- **Not now** → say how to come back ("set up Idea to Delivery") and stop.

**Welcome back** (a profile exists): show a five-line summary of it first (team, way of working, jobs, tools, where it's saved).

| Header | Question | Options |
|---|---|---|
| `Welcome back` | Your profile for <team> is set up. What would you like to do? | **Change something (Recommended)** · **Fill in what's still open** (only when fields are `ask when needed`) · **Add a tool** · **Show my setup** |

Then only the cards that cover the change, with the progress counting those cards only (`Step 1 of 2`).

**Show my setup**, or the user asking for it directly ("show my setup", "what did I set up?"): show the cheat sheet (`references/quick-start.md`) and stop. No card, no questions, nothing written.

**If the user's message already says what changed** ("we've moved to 3-week sprints"), skip the Welcome back card: show the summary, then go straight to the before → after for that change.

## 1 · How you work and your jobs

One line first: the way the team works changes which questions come next.

| Header | Question | Options |
|---|---|---|
| `How you work` | How does your team plan its work? | **Scrum (Recommended)**: fixed-length sprints · **Kanban**: work pulled continuously, no sprints · **Scrumban**: sprints, with WIP limits · **Not sure yet** |
| `Plan & write` | Which of these will you use? (multi-select) | Analysis · Assumptions · Pages · Diagrams |
| `Deliver` | And which of these? (multi-select) | Tickets · Test cases · Grooming · Delivery reports |

If the tracker is already connected and shows the way of working (a Jira board is typed Scrum or Kanban), put that option first as `(Recommended)` and say why in its description.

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

## 2 · Your tools

One question per job family the picked jobs need, all on one card: tickets (Tickets, Grooming, Delivery reports), pages (Pages, Analysis), diagrams (Diagrams), test cases (Test cases).

| Header | Question | Usual options (connected ones first) | Fallback, always last |
|---|---|---|---|
| `Tickets` | Where do your tickets live? | Jira · GitHub Issues · Azure DevOps | **None yet (export)**; also supported: Linear, ClickUp, Trello, Asana, monday.com |
| `Pages` | Where do requirement pages live? | Confluence · Google Docs · SharePoint | **None yet (export)**; also supported: Notion, OneDrive, Obsidian |
| `Diagrams` | Where should diagrams go? | draw.io · Miro · Figma (FigJam) | **Mermaid (no tool needed)**; also supported: Confluence whiteboards |
| `Test cases` | Where do test cases get imported? | CSV / spreadsheet · TestRail · Zephyr | **We don't write them**; also supported: AIO, Xray |

The fallback never blocks anything: with `export`, tickets and pages arrive as files to paste or import. A tool typed under Other that has no adapter goes to "A tool with no adapter" below.

## 3 · Sources and connections

| Header | Question | Options (multi-select) |
|---|---|---|
| `Sources` | Where do requirements usually reach you from? | Email · Slack or Teams · Shared files (Google Drive, SharePoint, OneDrive) · Figma designs |

(Other covers an Obsidian vault, a repo, or attachments and paste. For an Obsidian vault, ask whether it's personal or shared with the team: `../../adapters/docs/obsidian.md`.) This matters as much as the tracker: analysis and tickets read their sources from here.

**Then show where things stand**, plainly:

```
Tickets     Jira            connected ✓
Pages       Confluence      connected ✓
Diagrams    draw.io         not connected
Sources     Google Drive    connected ✓
            Slack           not connected
```

For anything not connected, one card:

| Header | Question | Options |
|---|---|---|
| `Connect` | Connect <the missing ones> now? | **Connect now (Recommended)**: I'll find the connector, you sign in · **Later**: use <the fallback> until then |

- **Connect now:** search the connector registry for each product by name and by job ("draw.io", "diagrams"), and put what you find in front of the user to add in one click. The user signs in themselves: never ask for a token or a password.
- **No connector exists:** say so once and name what the team gets instead (export for tickets and pages, Mermaid for diagrams, a CSV for test cases).
- **Later:** record it as `not connected yet`, and say which fallback each one uses, so nobody is surprised by a markdown file when they expected a ticket.

**Then fill in what the tools can tell you.** With the ticket tool connected, resolve rather than ask: the project, its boards and how each picks issues, the issue types, estimate fields and statuses. Turn what's left into one card, built from what you found:

| Header | Question | Options |
|---|---|---|
| `Board` | Which board do you work on? | Up to 4 boards found, the most active first |
| `Retired` | Which status means "no longer valid"? Nothing is ever deleted, so this is how tickets are retired. | Up to 4 statuses that look like it (`Won't Do`, `Cancelled`, `No Longer Valid`), never a plain "Done" |
| `How you work` | Only if the tracker disagrees with step 1: "You said Scrum, but the Payments board is a Kanban board. Which should I use?" | The two answers |

Never write resolved IDs into the profile. They are looked up live each session.

## 4 · Your team

**First, one text message** for what only the user can type, with an example to copy and edit:

> Step 4 of 6 · Tell me about your product, in your own words:
> - **Roles** (3 to 6 kinds of user): e.g. *Admin, Merchant, Customer, Support agent*
> - **Terms people mix up**, if any: e.g. *Payout = money sent to the merchant's bank (not a refund)*
> - **How to credit you** on pages and tickets: e.g. *A. Rivera (product owner)*

Then one card:

| Header | Question | Options |
|---|---|---|
| `Spec lang` | Which language are your specs written in? | **The language the user is writing in (Recommended)**, then up to three others the team is likely to use, never the same one twice |
| `UI lang` | And the product's screens? | **Same as the specs (Recommended)** · Arabic (right-to-left) · Another language |
| `Platform` | Does the product sit on a shared platform or another team's service (sign-in, payments, notifications)? | **No (Recommended)** · Yes, I'll name it |
| `Decisions` | Who decides platform, legal and technical questions? | **Roles are enough (Recommended)**: e.g. Platform lead, Legal team · I'll name people |

"Yes, I'll name it" and "I'll name people" are followed by one short text question each.

## 5 · The details

Most teams take the recommended settings. Offer that first, and list in one line what it means for this team (built from the tables below and the step 1 answer).

| Header | Question | Options |
|---|---|---|
| `Details` | Use the recommended settings for the rest? | **Use recommended (Recommended)**: <the one-line list> · **Let me choose** |

**Use recommended:** write the defaults below. A few settings have no default (WIP limits, where test cases are imported, who is on the team): ask the ones that apply in one short text message, or write them `ask when needed` if the user would rather decide later.

**Let me choose:** turn the rows that apply into cards of up to 4 questions each, recommended option first.

| Setting | Who | Options | Default |
|---|---|---|---|
| Sprint length | Scrum, Scrumban | 1 week · 2 weeks · 3 weeks · 4 weeks | 2 weeks |
| WIP limit per column, and the column that means started | Kanban, Scrumban | Text | Ask; "none yet" is fine |
| How often to review and refill the ready column | Kanban | Weekly · Every 2 weeks · Monthly | Every 2 weeks |
| Ticket template | Tickets | 8-section default · Lean, 4 sections · Paste our own | `default-8` |
| Estimates | Tickets | Points and time · Points only · T-shirt sizes · None | Scrum `points+time`, Kanban `none`, Scrumban `points` |
| Estimate bands | Tickets, with estimates | The defaults · Our own | Defaults |
| Decision log numbering | Pages | `DEC-001` · Plain numbers · Our own | `DEC-001` |
| Source tags on rules | Pages | The defaults (`[Contract]`, `[Legal]`, `[Docs]`, `[Decided n]`) · Our own | Defaults |
| Page style | Pages | Built-in templates · Our house style | Built-in |
| Importer reads quoted fields? | Test cases | Not tested: no commas in fields · Yes, tested | `strict` |
| Where cases are imported | Test cases | Text: a path like `Payments->ACM-412` | Ask |
| A ticket asking QA to write cases | Test cases | None · Yes, I'll name it | None |
| Definition of Ready | Grooming | Built-in (12 checks) · Our own | Built-in |
| Who is on the team | Delivery reports | Text: roles and counts, no names | Ask |

## A tool with no adapter

1. Check whether a connector for it exists; if not, say so and offer `export`.
2. Look at what the connector actually offers, and map its actions to the jobs: create an item, update it, link items, comment, list sprints or iterations, change status.
3. Write the adapter from `../../adapters/_template.md`, including the "what this tool cannot do" section, which is the part that matters.
4. Show it to the user before saving, and mark it beta until they have used it once.

## Check nothing is missing (before the review)

Walk this table for the jobs the user picked. Anything still blank is asked now, in one short card or message, not left for a skill to trip over later.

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

## 6 · Review

Show the profile as a short summary table first (`Area | Setting`: way of working, jobs, each tool and whether it's connected, roles, languages, estimates), not as the raw file. For an update, show only the before → after of the fields that changed.

| Header | Question | Options |
|---|---|---|
| `Review` | Save this profile? | **Save in this project (Recommended)**: `./team-profile.md`, settings for this product · **Save for all my projects**: `~/.idea-to-delivery/team-profile.md` · **Change something** |
| `Guide` | Also keep a one-page quick-start guide next to it? | **Yes (Recommended)**: `idea-to-delivery-guide.md`, beside the profile, refreshed whenever the profile changes · **No, the summary on screen is enough** |

Where the card can show a preview, attach the full profile file to each save option. Never save inside the plugin's own folder: that is a cache, and an update wipes it. The guide goes in the same folder as the profile, never on the Desktop or anywhere else (`references/quick-start.md`). When updating a profile that already has a guide beside it, leave out the `Guide` question: say the guide will be refreshed to match, and the save covers both.

Then write it (and the guide, if they said yes), read both back, and give the paths. For an update, leave every unchanged field exactly as it was. If nothing here can write a file, give the user the profile as a file or as text to save themselves, and say exactly where to put it.

**Change something** → ask which area, in one card, and go back to that step only. The `Guide` answer waits for the next review.

## ✅ Cheat sheet

Straight after saving, show the cheat sheet from `references/quick-start.md`: one row per job they picked, naming their real tools and settings, with two things they can now say. It answers "what did I just set up, and what do I do now?" without opening a file.

## 🚀 First win

Don't end on a form. Right under the cheat sheet:

| Header | Question | Options |
|---|---|---|
| `Next` | Want to try it now? Nothing gets created until you say so. | **Draft a ticket from notes (Recommended)** · **Analyse a document** · **Try the samples** · **Done for now** |

Hand over to the skill that fits: notes → story-writer, a document → requirements-analysis, the samples → `../../samples/README.md`.

## Rules

- **Cards, not an interview.** Group questions onto cards, recommended option first; a long run of single questions is the fastest way to lose someone.
- **Never invent a setting.** An unanswered field is written as `ask when needed`, never guessed.
- **No secrets in the profile:** no tokens, no passwords, no connection strings. Setup finds connectors and shows the user where to add them; the user signs in.
- **A missing connector is never a blocker.** Record it, name the fallback, carry on.
- **Changing an existing profile** shows a before → after and needs a yes, like any other write.
