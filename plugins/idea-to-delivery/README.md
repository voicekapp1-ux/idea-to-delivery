# Idea to Delivery

A toolkit for the people who turn a requirement into something a team can build: business analysts, product owners, and anyone doing both jobs.

It covers one path, end to end:

```
sources → analysis → assumptions → page → diagram → tickets → test cases → grooming → delivery report
```

Three things make it different from a set of prompt templates:

- **It works in your tools.** Tickets and pages are created in your tracker and your docs tool, not pasted into them.
- **Nothing is written without a preview.** Every create or edit is shown in full and waits for your yes. Only the thing you asked about is touched.
- **Every rule points at its source.** A page, a clause, a decision ID. What isn't in a source is a gap or a question, never a filled-in answer.

## Install

In Claude Code:

```
/plugin install idea-to-delivery --marketplace voicekapp1-ux/idea-to-delivery
```

Or try it for one session from a downloaded copy, without installing:

```
claude --plugin-dir /path/to/idea-to-delivery
```

Install the **whole folder**, never a single skill from it: every skill reads the shared rules and its tool adapter through relative paths, and on its own it loses both without saying so. To keep a downloaded copy, unzip the folder into `~/.claude/skills/`. Full instructions, including the marketplace layout and the Claude app, are in `INSTALL.md`.

Then say **"set up Idea to Delivery"**. Setup takes about five minutes.

## The first five minutes

Setup looks at what you already have connected, helps you connect what's missing, asks which jobs you do and how your team works, and writes one file: your **team profile**. That file holds everything specific to you (project, boards, template, estimates, roles, glossary), and it is the only file you need to change when something about your team changes.

Then try the shortest useful thing:

> "Here are my notes from the refinement call. Draft a ticket."

Nothing is created until you say so.

**No notes to hand?** `samples/` has an invented team's profile, refinement notes, a spec and a backlog, with a list of requests to paste. It works with nothing connected, and takes two minutes.

## The skills

| Skill | What it does |
|---|---|
| `team-profile-setup` | Finds your tools, asks the short list, writes the team profile |
| `requirements-analysis` | Process maps, gap analysis, coverage checks, breaking a contract or regulation into system requirements; use cases, numbered requirements and a traceability matrix from requirement to ticket to test |
| `assumption-mapping` | Ranks the beliefs a plan rests on, and designs the cheapest check for each |
| `page-writer` | Requirement pages, hubs, decision logs, gap analyses, API pages. Drafts first |
| `diagram-builder` | Flows, lifecycles, swimlanes and architecture, in one consistent style |
| `story-writer` | Tickets in your template, on the right board, with estimates, links and quality checks |
| `test-cases` | Base manual test cases for a story, traced to its criteria, as an importable CSV |
| `backlog-grooming` | Backlog health, sprint-readiness, stale and oversized items, the refinement agenda |
| `sprint-reports` | Sprint reports and capacity planning, or flow reports and forecasts for Kanban teams; retros. From real tracker data |

Each skill does one job and hands the next step to whoever owns it.

## Tools

The skills describe the job; an **adapter** says how that job is done in one tool. Change tool, change adapter.

| Job | Supported | Tested |
|---|---|---|
| Tickets | Jira, Linear, Azure DevOps, GitHub Issues, ClickUp, Trello, Asana, monday.com, export | Jira |
| Pages | Confluence, Notion, Google Docs, SharePoint / Word, OneDrive / Word, export | Confluence |
| Diagrams | draw.io, Confluence whiteboards, Miro, Figma (FigJam), Mermaid | draw.io, whiteboards |
| Test cases | CSV, AIO, Xray, TestRail, Zephyr | CSV, AIO |

Adapters marked **beta** were written from the tool's documentation and haven't been run against a live account; the skill will tell you when something doesn't match.

Figma design files are also read (never edited) for a story's screens and exact UI texts.

**With nothing connected, everything still works.** You get the same previews and the same quality checks, and the output arrives as markdown or CSV to paste or import. See `adapters/README.md` to add your own tool.

## How it's laid out

```
skills/      one folder per skill; SKILL.md plus references read only when needed
shared/      the rules every skill follows: safety, sources, dependencies, UI language, roles
adapters/    how each job is done in each tool, and what that tool cannot do
profiles/    the template for your team profile, and a filled-in example
examples/    a finished ticket and its test cases, for an invented team
samples/     inputs to try it on in two minutes, with nothing connected
evals/       checks that the right skill answers and the rules below hold; see evals/README.md
```

Nothing team-specific belongs in a skill. If you find yourself editing a skill to fit your team, the setting probably belongs in the profile.

## Rules it will not break

1. Preview before every write, and wait for an explicit yes.
2. Never invent a rule, a number, a person, a link or a legal position. Unknown is `TBD`, listed as a gap.
3. Only touch what you asked about. Anything else is listed and confirmed with it.
4. Never delete. Retire, mark as replaced, link what replaces it.
5. Mask personal data before it reaches a ticket or a page.
6. Decisions above your level go to the person who owns them, with a drafted question. It never answers for them.

## Credits and licence

The test-case writing approach was adapted from a QA skill by [@ahmedaltawaam](https://github.com/ahmedaltawaam), used with permission.

Licensed under the [Apache License 2.0](LICENSE): use it, change it and share it, commercially or not. Keep the `LICENSE` and `NOTICE` files with any copy you pass on, and say what you changed.
