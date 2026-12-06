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
| Each card's questions, options and defaults, as its step comes up | `references/cards.md` |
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

## 0. Look before asking (no card)

**First, look for a profile that already exists**, in the places `../../shared/team-profile.md` lists. This decides which of two jobs setup is doing.

| Found | What setup does |
|---|---|
| A profile exists | **Update it. Never start over.** Open with the Welcome back card, then show only the cards for what changes and for fields that are blank or `ask when needed` |
| No profile | The full flow |

Someone running setup a second time has settings worth keeping, and probably doesn't remember what they answered the first time. Making them redo the interview is how a toolkit loses a user.

**Never overwrite a file you haven't read.** Before writing to any path, check whether something is already there. If it is, read it, show a before → after, and wait for a yes. If the file is there but isn't a profile this toolkit wrote, say so and pick another name rather than replacing someone else's file.

**Then check the connectors** this session has, so the cards can mark them as connected.

Nothing outside the profile, and the guide file beside it, is ever touched; a new adapter is written only when the user asks for one. Setup doesn't change other plugins or skills, doesn't alter the team's tools, and writes nothing to the tracker or the docs tool.

## Step by step

Each step's exact card is in `references/cards.md`, under the same heading. Read that section when the step comes up, not all at once.

**Ask only what the team's jobs and way of working need.** A Kanban team is never asked about sprint length, and a team that doesn't write test cases never sees the importer question.

| Step | What it settles | Must not be skipped |
|---|---|---|
| 👋 Welcome | Start, try the samples, or not now. With a profile: Welcome back (change something, fill in what's open, add a tool, show my setup) | Saying that nothing is saved until the user approves |
| 1 · How you work and your jobs | Scrum, Kanban or Scrumban, and which jobs. This answer decides which questions come later | The way of working is asked first; "Not sure" is never guessed |
| 2 · Your tools | One question per tool the jobs need; the export fallback always offered last | — |
| 3 · Sources and connections | Where requirements arrive; connect what's missing (the user signs in themselves); confirm the board, the retired status, and the way of working from the tracker | Never ask for a token or password. Never write resolved IDs into the profile |
| 4 · Your team | Roles, terms and how to credit the user (one text message), languages, platform, decision owners | — |
| 5 · The details | "Use the recommended settings?" or choose each | Settings with no default are asked or written `ask when needed`, never guessed |
| Check nothing is missing | Every field the picked jobs need is filled or deliberately `ask when needed` | Always, before the review |
| 6 · Review | A summary, then where to save and whether to keep a guide file | Nothing is written before this yes |
| ✅ Cheat sheet | What they set up and what they can now say (`references/quick-start.md`) | Always, after saving |
| 🚀 First win | Draft a ticket, analyse a document, try the samples, or done | — |

**Shortcuts.** "Show my setup" (asked directly or picked on Welcome back) shows the cheat sheet and stops: no card, nothing written. When the user's message already says what changed ("we've moved to 3-week sprints"), skip Welcome back and go straight to the before → after for that change.

## Saving

- **Where:** this project's folder (`./team-profile.md`) or the user's home folder (`~/.idea-to-delivery/team-profile.md`). **Never inside the plugin's own folder:** it is a cache, and an update wipes it.
- **The guide file**, if the user wants one, goes next to the profile as `idea-to-delivery-guide.md`, never on the Desktop or anywhere else, and is refreshed with the profile (`references/quick-start.md`).
- **Write, then read back,** and give the paths. For an update, leave every unchanged field exactly as it was.
- **Nothing can write a file here:** give the user the profile as a file or as text, and say exactly where to save it.

## A tool with no adapter

1. Check whether a connector for it exists; if not, say so and offer `export`.
2. Look at what the connector actually offers, and map its actions to the jobs: create an item, update it, link items, comment, list sprints or iterations, change status.
3. Write the adapter from `../../adapters/_template.md`, including the "what this tool cannot do" section, which is the part that matters. Save it next to the profile, as `.idea-to-delivery/adapters/<job>/<tool>.md` (or under `~/.idea-to-delivery/` for a profile saved there), never inside the plugin's folder (`../../shared/team-profile.md`, "Your own adapters").
4. Show it to the user before saving, and mark it beta until they have used it once.

## Rules

- **Cards, not an interview.** Group questions onto cards, recommended option first; a long run of single questions is the fastest way to lose someone.
- **Never invent a setting.** An unanswered field is written as `ask when needed`, never guessed.
- **No secrets in the profile:** no tokens, no passwords, no connection strings. Setup finds connectors and shows the user where to add them; the user signs in.
- **A missing connector is never a blocker.** Record it, name the fallback, carry on.
- **Changing an existing profile** shows a before → after and needs a yes, like any other write.
