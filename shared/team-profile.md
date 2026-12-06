# The team profile

One file holds everything that differs between teams. The skills hold the method; the profile holds the settings. Nothing team-specific belongs in a skill.

## Finding it

Look in this order, and use the first one found:

1. `./team-profile.md` or `./.idea-to-delivery/team-profile.md` in the folder you are working in
2. `~/.idea-to-delivery/team-profile.md`

**Never inside this plugin's own folder.** An installed plugin lives in a cache that is replaced when the plugin updates, so a profile kept there is lost on the next update, usually without anyone noticing. This folder holds only the blank template, `team-profile-template.md`.

None found → say so in one line and run the `team-profile-setup` skill. Never guess a project key, a board or a template.

A team with several products can keep one profile per product (`team-profile-<product>.md`) and say which one to use.

## Your own adapters

An adapter written for a tool this plugin doesn't cover (by setup, or by hand from `../adapters/_template.md`) is saved **outside the plugin**, like the profile, so an update can't wipe it:

1. `./.idea-to-delivery/adapters/<job>/<tool>.md` in the folder you are working in (one product or repo)
2. `~/.idea-to-delivery/adapters/<job>/<tool>.md` (follows you everywhere)

`<job>` is `tickets`, `docs`, `diagrams` or `tests`. Skills look in those two places first, then in the plugin's own `adapters/`. A team's own copy of a supplied adapter (say, a changed `jira.md`) wins over the plugin's, so it survives updates too.

## Fields

| Field | What it sets | Example |
|---|---|---|
| `team` | Name used in output | Acme Payments |
| `tickets` | Ticket tool + the adapter to read | `jira` → `adapters/tickets/jira.md` |
| `tickets_project` | Project key or workspace | `ACM` |
| `tickets_boards` | Board names and how each one picks issues | Payments → label `payments` |
| `docs` | Docs tool + adapter | `confluence` → `adapters/docs/confluence.md` |
| `docs_space` | Space, database or folder for requirement pages | `PAY` |
| `sources` | Where requirements reach the team from, and whether each is connected | Drive ✓, email ✓, Slack (not connected yet) |
| `diagrams` | Diagram tool + adapter | `drawio` |
| `diagrams_location` | Where saved diagrams go, for tools that keep them in one place (a Miro board, a FigJam file, a whiteboard's parent page) | `Payments flows` board |
| `brand_colours` | The team's own diagram palette, when it differs from the built-in one; same meanings, different colours | built-in |
| `tests` | Test-case tool + adapter | `csv` |
| `tests_quoting` | `strict` (default) or `quoted`, once the team has tested their importer | `strict` |
| `tests_folder` | Where cases are imported | `Payments->ACM-412` |
| `qa_ticket` | The ticket or sub-task that asks QA to write the cases, if the team uses one | `QA Write Test Cases` |
| `template` | Which ticket template: `default-8`, `lean`, or the team's own pasted in | `default-8` |
| `estimates` | `points+time`, `points`, `sizes` or `none` | `points+time` |
| `estimate_bands` | The team's own bands, when they differ from the defaults | default |
| `retired_status` | The status that means "no longer valid", since nothing is ever deleted | `No Longer Valid` |
| `definition_of_ready` | The team's own, when they have one | built-in (12 checks) |
| `roles` | The product's user roles, used in stories, diagrams and test cases | Admin, Merchant, Customer, Support agent |
| `spec_language` | Language the specs are written in | English |
| `ui_language` | Language of the product's UI texts, when it differs | Arabic (RTL) |
| `glossary` | Terms with a fixed meaning, and terms not to confuse | Payout = transfer to the merchant's bank |
| `platform` | A shared platform or core the product depends on, if any | Acme Core (sign-in, notifications) |
| `escalate` | Who decides what, by topic: platform, legal, technical, business, and optionally security (the technical owner when not set) | platform → Platform lead; legal → Legal team; business → Product owner |
| `decision_log` | Where decisions are recorded and how they are numbered | `DEC-001` on the Decisions page |
| `source_tags` | The tags the team puts on rules to show where they came from | `[Contract]`, `[Legal]`, `[Docs]`, `[Decided n]` |
| `page_style` | A house page style to keep instead of the built-in templates | built-in |
| `owner` | How the user is credited as owner on pages and tickets | their name or handle |
| `cadence` | `sprints` (Scrum), `scrumban` (sprints with WIP limits) or `flow` (Kanban: work is pulled continuously). Wherever a skill says "sprint teams", `scrumban` counts as one | `sprints` |
| `sprint_length` | How long a sprint runs (sprint teams) | 2 weeks |
| `review_cadence` | How often a flow team reviews its numbers and refills the ready column | every 2 weeks |
| `wip_limits` | Work-in-progress limit per column, and which column counts as started (Kanban and Scrumban teams) | In progress 4, Review 2; started = In progress |
| `team_shape` | Who is on the team, by role and count | 2 developers, 1 QA |
| `jobs` | Which of this plugin's jobs the team uses. `analysis` includes meeting notes; `delivery-reports` includes release notes | analysis, assumptions, pages, diagrams, tickets, test-cases, grooming, delivery-reports |

## Rules

- A skill reads the profile, not the user's memory of it. If a field it needs is missing, it asks once and offers to add it to the profile.
- A field written as `ask when needed` was left open on purpose: ask the user at the time, and don't treat it as an oversight.
- The profile records settings, never secrets. No tokens, no passwords.
- When a setting turns out to be wrong during a task, fix the profile with the user's yes, so the next task starts right.
