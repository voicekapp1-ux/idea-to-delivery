<p align="center">
  <img src="assets/icon.png" alt="Idea to Delivery" width="120">
</p>

<h1 align="center">Idea to Delivery</h1>

<p align="center">
  <strong>From a messy requirement to tickets, tests and a sprint report, without anything made up along the way.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-0.3.1-2f6fde" alt="Version 0.3.1">
  <img src="https://img.shields.io/badge/Claude%20Code-plugin-d97757" alt="Claude Code plugin">
  <img src="https://img.shields.io/badge/skills-11-58cc8c" alt="11 skills">
  <img src="https://img.shields.io/badge/tools-24-94b6e6" alt="24 tools">
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-Apache%202.0-162e54" alt="Apache 2.0 licence"></a>
</p>

---

A [Claude Code](https://claude.com/claude-code) plugin for **business analysts, product owners**, and anyone doing both jobs. Give it meeting notes, a spec, a contract or a backlog, and it does the work in between: analyses it, finds what's missing, writes the pages, draws the flows, raises the tickets, drafts the test cases, grooms the backlog and reports on delivery.

It works **in the tools your team already uses**: Jira, Confluence, GitHub, ClickUp, Notion, Obsidian, Figma and more. With nothing connected, you get the same results as files to paste or import.

```
📥 sources → 🗒️ meeting notes → 🔍 analysis → 🎯 assumptions → 📄 page → 🗺️ diagram → 🎫 tickets → ✅ test cases → 🧹 grooming → 📊 delivery report → 📣 release notes
```

## ✨ Why it's different

| | |
|---|---|
| 👀 **Preview before every change** | Every ticket, page or file is shown in full first, and nothing is written until you say yes. A reply that also asks for a change isn't a yes. |
| 🚫 **Nothing invented** | No made-up rules, numbers, people or legal positions. What isn't in a source becomes `TBD` and a question for the right person. |
| 🔗 **Every rule traced to its source** | Each finding cites its page, clause or decision. Requirements trace through to the ticket and the test that proves them. |
| 🎯 **Only what you asked** | Anything else that would change, another ticket or page, is listed in the preview and confirmed with the rest. Never a side effect. |
| 🗄️ **Nothing deleted** | Tickets are retired and pages marked as replaced, so the history stays. |
| 🔒 **Personal data masked** | Names, phones, emails and IDs pasted from logs or support tickets are masked before they reach a ticket or page. |
| 🧭 **Decisions go to their owner** | Platform, legal and technical calls go to the person who owns them, with a drafted question. It never answers for them. |
| 🌍 **Any language, including right-to-left** | Specs in one language, screens in another (Arabic, Hebrew…), with every UI text copied exactly. |

## 🧰 The skills

| | Skill | What it does |
|---|---|---|
| ⚙️ | **team-profile-setup** | Finds your connected tools, asks a short list of questions, and writes the one file that holds your team's settings |
| 🗒️ | **meeting-notes** | Turns a transcript or rough notes into decisions, open questions by owner and actions, with nothing guessed, and hands each to the skill that owns it |
| 🔍 | **requirements-analysis** | Process maps, gap analysis, coverage checks, contracts and regulations broken into system requirements, use cases, numbered requirements and a traceability matrix |
| 🎯 | **assumption-mapping** | Ranks the beliefs a plan rests on by risk, and designs the cheapest check for each before the team builds on them |
| 📄 | **page-writer** | Requirement pages, hubs, decision logs, gap analyses and API pages, saved as drafts and published only when you say |
| 🗺️ | **diagram-builder** | Process flows, swimlanes, lifecycles and architecture diagrams, in one consistent style |
| 🎫 | **story-writer** | Tickets in your template, on the right board, with estimates, links and quality checks; splits, updates and comment replies |
| ✅ | **test-cases** | Base manual test cases traced to every acceptance criterion, exported as a CSV your test tool imports |
| 🧹 | **backlog-grooming** | Sprint-readiness against your Definition of Ready; stale, duplicate and oversized items; the refinement agenda |
| 📊 | **sprint-reports** | Sprint reports and capacity planning, or flow reports and forecasts for Kanban teams; retros with tracked actions |
| 📣 | **release-notes** | Release notes for customers and a stakeholder update from the tickets that actually shipped, with retired, untested and unproven work listed apart and every line traced to its ticket |

Each skill does one job and hands the next step to the skill that owns it.

## 🔌 Works with

| Job | Tools |
|---|---|
| 🎫 Tickets | Jira · Linear · Azure DevOps · GitHub Issues · ClickUp · Trello · Asana · monday.com |
| 📄 Pages | Confluence · Notion · Google Docs · SharePoint · OneDrive · Obsidian |
| 🗺️ Diagrams | draw.io · Confluence whiteboards · Miro · Figma (FigJam) · Mermaid |
| ✅ Test cases | CSV · AIO · Xray · TestRail · Zephyr |
| 📥 Sources | Email · Slack or Teams · Google Drive · SharePoint · OneDrive · Obsidian notes · Figma designs · a repo · pasted text |

Jira, Confluence, draw.io, Confluence whiteboards and Mermaid have been used for real, and the CSV and AIO import files tested; the rest are marked **beta** and say so when something doesn't match. **No tool connected?** Everything still works, and the output arrives as markdown or CSV.

## 🚀 Get started

**1. Install** in Claude Code:

```
/plugin install idea-to-delivery --marketplace voicekapp1-ux/idea-to-delivery
```

**2. Try it in two minutes** with the [samples](samples/): an invented team's notes, spec and backlog, with requests to paste. Nothing needs to be connected.

**3. Set it up for your team:** say **"set up Idea to Delivery"**. A short card-by-card onboarding (how you work, your jobs, your tools, your team) takes about five minutes, offers a recommended answer for every choice, saves nothing until you approve the summary, and ends with a cheat sheet of what you can now ask for. Say **"show my setup"** any time to see it again.

Then try:

> 💬 "Here's the transcript from today's refinement call. What did we decide?"
>
> 💬 "Here are my notes from the refinement call. Draft a ticket."
>
> 💬 "Run a gap analysis on this spec."
>
> 💬 "Groom the backlog and tell me what's sprint-ready."
>
> 💬 "Write the test cases for ACM-412."

## 📁 How it's laid out

```
.claude-plugin/   the plugin manifest, and the marketplace file that makes this repo installable
skills/           one folder per skill: SKILL.md, plus references read only when a task needs them
shared/           the rules every skill follows, and the blank team profile
adapters/         how each job is done in each tool, and what that tool cannot do
samples/          an invented team to try it on, and a finished ticket and its test cases
evals/            checks that the right skill answers and the rules above hold
assets/           the icon
```

Nothing team-specific belongs in a skill. If you find yourself editing a skill to fit your team, the setting probably belongs in your team profile.

Install the **whole plugin**, never a single skill from it: every skill reads `shared/` and its tool adapter through relative paths, and on its own it loses both without saying so.

## 📚 More

- 🛠️ [INSTALL.md](INSTALL.md): other ways to install, including the Claude app
- 🔌 [Adapters](adapters/README.md): how each tool is used, and how to add your own
- 🧪 [Evals](evals/README.md): the checks that the right skill answers and the rules hold
- 📝 [CHANGELOG.md](CHANGELOG.md): what changed

## 🙏 Credits

- Created and maintained by Mohammad M. Elsaheb.
- The test-case writing approach was adapted from a QA skill by [@ahmedaltawaam](https://github.com/ahmedaltawaam), used with permission.

## 📜 Licence

[Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for attribution.
