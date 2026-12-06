# Setup cards

The exact content of each card, read as each step comes up. The rules for every card (headers, progress line, recommended option first, the text fallback) are in `../SKILL.md`, under "How the cards work".

## 👋 Welcome

Three short lines first: setup writes one file, the team profile, which every other skill reads; it takes about five minutes, in up to six short steps; nothing is saved until the user approves the summary at the end.

| Header | Question | Options |
|---|---|---|
| `Welcome` | Set up Idea to Delivery for your team now? | **Start setup (Recommended)**: about 5 minutes, nothing saved until you approve · **Try the samples first**: see it work on an invented team, with nothing connected · **Not now** |

- **Try the samples first** → explain `../../../samples/README.md` in three lines (copy six files into an empty folder, paste a request), and offer setup again when they're done.
- **Not now** → say how to come back ("set up Idea to Delivery") and stop.

**Welcome back** (a profile exists): show a five-line summary of it first (team, way of working, jobs, tools, where it's saved).

| Header | Question | Options |
|---|---|---|
| `Welcome back` | Your profile for <team> is set up. What would you like to do? | **Change something (Recommended)** · **Fill in what's still open** (only when fields are `ask when needed`) · **Add a tool** · **Show my setup** |

Then only the cards that cover the change, with the progress counting those cards only (`Step 1 of 2`).

**Show my setup**, or the user asking for it directly ("show my setup", "what did I set up?"): show the cheat sheet (`quick-start.md`) and stop. No card, no questions, nothing written.

**If the user's message already says what changed** ("we've moved to 3-week sprints"), skip the Welcome back card: show the summary, then go straight to the before → after for that change.

## 1 · How you work and your jobs

One line first: the way the team works changes which questions come next.

| Header | Question | Options |
|---|---|---|
| `How you work` | How does your team plan its work? | **Scrum (Recommended)**: fixed-length sprints · **Kanban**: work pulled continuously, no sprints · **Scrumban**: sprints, with WIP limits · **Not sure yet** |
| `Plan & write` | Which of these will you use? (multi-select) | Analysis and meeting notes · Assumptions · Pages · Diagrams |
| `Deliver` | And which of these? (multi-select) | Tickets · Test cases · Grooming · Reports and release notes |

If the tracker is already connected and shows the way of working (a Jira board is typed Scrum or Kanban), put that option first as `(Recommended)` and say why in its description.

**What the first answer changes:**

| | Scrum | Kanban | Scrumban |
|---|---|---|---|
| Profile | `cadence: sprints` | `cadence: flow` | `cadence: scrumban`, plus `wip_limits` |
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

(Other covers an Obsidian vault, a repo, or attachments and paste. For an Obsidian vault, ask whether it's personal or shared with the team: `../../../adapters/docs/obsidian.md`.) This matters as much as the tracker: analysis and tickets read their sources from here.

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

> Step <n> of <total> · Tell me about your product, in your own words:
> - **Roles** (3 to 6 kinds of user): e.g. *Admin, Merchant, Customer, Support agent*
> - **Terms people mix up**, if any: e.g. *Payout = money sent to the merchant's bank (not a refund)*
> - **How to credit you** on pages and tickets: e.g. *A. Rivera (product owner)*

Then one card:

| Header | Question | Options |
|---|---|---|
| `Spec lang` | Which language are your specs written in? | **The language the user is writing in (Recommended)**, then up to three others the team is likely to use, never the same one twice |
| `UI lang` | And the product's screens? | **Same as the specs (Recommended)** · Arabic (right-to-left) · Another language |
| `Platform` | Does the product sit on a shared platform or another team's service (sign-in, payments, notifications)? | **No (Recommended)** · Yes, I'll name it |
| `Decisions` | Who decides platform, legal, technical, and business or scope questions? | **Roles are enough (Recommended)**: e.g. Platform lead, Legal team, Product owner · I'll name people |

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
| Where diagrams are saved | Diagrams, in Miro, Figma or whiteboards | Text: the board, file or parent page | Ask |
| Diagram colours | Diagrams | Built-in palette · Our brand colours | Built-in |
| Importer reads quoted fields? | Test cases | Not tested: no commas in fields · Yes, tested | `strict` |
| Where cases are imported | Test cases | Text: a path like `Payments->ACM-412` | Ask |
| A ticket asking QA to write cases | Test cases | None · Yes, I'll name it | None |
| Definition of Ready | Grooming | Built-in (12 checks) · Our own | Built-in |
| Who is on the team | Delivery reports | Text: roles and counts, no names | Ask |

## Check nothing is missing (before the review)

Walk this table for the jobs the user picked. Anything still blank is asked now, in one short card or message, not left for a skill to trip over later.

| Job | Fields it needs |
|---|---|
| Any | `team`, `roles`, `spec_language`, `ui_language`, `owner`, `escalate`, `sources`, `cadence`; then `sprint_length` (Scrum, Scrumban), `wip_limits` (Kanban, Scrumban), `review_cadence` (Kanban) |
| Analysis | `docs`, `glossary`, `platform`, `decision_log` |
| Assumptions | `platform`, `escalate` |
| Pages | `docs`, `docs_space`, `decision_log`, `source_tags`, `page_style` |
| Diagrams | `diagrams`, `roles`, `brand_colours`; `diagrams_location` for Miro, Figma and whiteboards |
| Tickets | `tickets`, `tickets_project`, `tickets_boards`, `retired_status`, `template`, `estimates`, `estimate_bands` |
| Test cases | `tests`, `tests_quoting`, `tests_folder`, `qa_ticket`, `roles` |
| Grooming | `tickets`, `tickets_boards`, `retired_status`, `definition_of_ready`, `estimates`, `estimate_bands` |
| Delivery reports | `tickets`, `tickets_boards`, `retired_status`, `team_shape`, `estimates` |

A field the user chose to leave open is written as `ask when needed`, so a later skill knows it was a choice and not an oversight.

## 6 · Review

Show the profile as a short summary table first (`Area | Setting`: way of working, jobs, each tool and whether it's connected, roles, languages, estimates), not as the raw file. For an update, show only the before → after of the fields that changed.

| Header | Question | Options |
|---|---|---|
| `Review` | Save this profile? | **Save in this project (Recommended)**: `./team-profile.md`, settings for this product · **Save for all my projects**: `~/.idea-to-delivery/team-profile.md` · **Change something** |
| `Guide` | Also keep a one-page quick-start guide next to it? | **Yes (Recommended)**: `idea-to-delivery-guide.md`, beside the profile, refreshed whenever the profile changes · **No, the summary on screen is enough** |

Where the card can show a preview, attach the full profile file to each save option. Never save inside the plugin's own folder: that is a cache, and an update wipes it. The guide goes in the same folder as the profile, never on the Desktop or anywhere else (`quick-start.md`). When updating a profile that already has a guide beside it, leave out the `Guide` question: say the guide will be refreshed to match, and the save covers both.

Then write it (and the guide, if they said yes), read both back, and give the paths. For an update, leave every unchanged field exactly as it was. If nothing here can write a file, give the user the profile as a file or as text to save themselves, and say exactly where to put it.

**Change something** → ask which area, in one card, and go back to that step only. The `Guide` answer waits for the next review.

## 🚀 First win

Don't end on a form. Right under the cheat sheet:

| Header | Question | Options |
|---|---|---|
| `Next` | Want to try it now? Nothing gets created until you say so. | **Draft a ticket from notes (Recommended)** · **Analyse a document** · **Try the samples** · **Done for now** |

Hand over to the skill that fits: notes → story-writer, a document → requirements-analysis, the samples → `../../../samples/README.md`.
