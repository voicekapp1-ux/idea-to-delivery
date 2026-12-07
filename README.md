<p align="center">
  <img src="assets/icon.png" alt="Idea to Delivery" width="120">
</p>

<h1 align="center">Idea to Delivery</h1>

<p align="center">
  A Claude Code plugin that takes a requirement from meeting notes or a document to tickets, test cases, delivery reports and release notes, with a preview before every change and a source for every rule.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-0.3.1-2f6fde" alt="Version 0.3.1">
  <img src="https://img.shields.io/badge/Claude%20Code-plugin-d97757" alt="Claude Code plugin">
  <img src="https://img.shields.io/badge/status-early%20release-f0a030" alt="Status: early release">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache%202.0-162e54" alt="Apache 2.0 license"></a>
</p>

---

## 🧭 Overview

Idea to Delivery is for business analysts, product owners and anyone who does both jobs. You give it meeting notes, a specification, a contract or a backlog. It does the work between the input and delivery: it analyses the material, finds what is missing, writes the pages, draws the flows, raises the tickets, drafts the test cases, grooms the backlog and reports on delivery.

It works in the tools your team already uses, such as Jira, Confluence, GitHub, ClickUp, Notion, Obsidian and Figma. With no tool connected, every skill still works and delivers its result as a Markdown or CSV file to paste or import.

```
📥 sources → 🗒️ meeting notes → 🔍 analysis → 🎯 assumptions → 📄 page → 🗺️ diagram
          → 🎫 tickets → ✅ test cases → 🧹 grooming → 📊 delivery report → 📣 release notes
```

## 🚦 Project status

Version 0.3.1 is an early release. Read this before you use it on a live project:

- Jira, Confluence, draw.io, Confluence whiteboards and Mermaid have been used in real work. The CSV and AIO import files have been tested. Every other integration is **beta**: it was written from the tool's documentation and has not been run against a live account.
- The plugin has not yet been tested by a team other than the one it came from.
- Flow (Kanban) reports, the requirements specification, meeting notes and release notes are new and have not been used on real team data.

Every write is previewed and needs your approval, so a beta integration cannot change anything without you seeing it first. Reports of what works and what does not are welcome: see [Contributing](#-contributing).

## ✨ Principles

Every skill follows the same rules. They are defined once, in `shared/working-rules.md`.

| Rule | What it means |
|---|---|
| 👀 Preview before every change | Each ticket, page or file is shown in full first. Nothing is written until you say yes. A reply that also asks for a change is not a yes. |
| 🚫 Nothing invented | No made-up rules, numbers, people or legal positions. Anything a source does not state becomes `TBD` and a question for the right person. |
| 🔗 Every rule traced to its source | Each finding cites its page, clause or decision. Requirements trace through to the ticket and the test that proves them. |
| 🎯 Only what you asked for | Any other change, such as another ticket or page, is listed in the preview and confirmed with the rest. There are no side effects. |
| 🗄️ Nothing deleted | Tickets are retired and pages are marked as replaced, so the history stays. |
| 🔒 Personal data masked | Names, phone numbers, emails and IDs pasted from logs or support tickets are masked before they reach a ticket or page. |
| 🧭 Decisions go to their owner | Platform, legal, technical and scope decisions go to the person who owns them, with a drafted question. The plugin never answers for them. |
| 🌍 Any language, including right-to-left | Specifications in one language and screens in another (for example Arabic or Hebrew), with every UI text copied exactly. |

## 🧰 Skills

| | Skill | What it does |
|---|---|---|
| ⚙️ | `team-profile-setup` | Finds your connected tools, asks a short set of questions and writes the one file that holds your team's settings. |
| 🗒️ | `meeting-notes` | Turns a transcript or rough notes into decisions, open questions by owner and actions, with nothing guessed, and hands each item to the skill that owns it. |
| 🔍 | `requirements-analysis` | Process maps, gap analysis, coverage checks, and contracts or regulations broken into system requirements, use cases, numbered requirements and a traceability matrix. |
| 🎯 | `assumption-mapping` | Ranks the assumptions a plan rests on by risk and designs the cheapest check for each one before the team builds on it. |
| 📄 | `page-writer` | Requirement pages, hubs, decision logs, gap analyses and API pages, saved as drafts and published only when you approve. |
| 🗺️ | `diagram-builder` | Process flows, swimlanes, lifecycles and architecture diagrams in one consistent style. |
| 🎫 | `story-writer` | Tickets in your template, on the right board, with estimates, links and quality checks. Also splits and updates tickets and drafts replies to comments. |
| ✅ | `test-cases` | Base manual test cases traced to every acceptance criterion, exported as a CSV that your test tool can import. |
| 🧹 | `backlog-grooming` | Sprint readiness against your Definition of Ready, plus stale, duplicate and oversized items and the refinement agenda. |
| 📊 | `sprint-reports` | Sprint reports and capacity planning for Scrum teams, flow reports and forecasts for Kanban teams, and retrospectives with tracked actions. |
| 📣 | `release-notes` | Customer release notes and a stakeholder update built from the tickets that shipped. Retired, untested and unproven work is listed separately, and every line traces to its ticket. |

Each skill does one job and hands the next step to the skill that owns it.

## 🔌 Supported tools

| Job | Tested | Beta |
|---|---|---|
| 🎫 Tickets | Jira | Linear, Azure DevOps, GitHub Issues, ClickUp, Trello, Asana, monday.com |
| 📄 Pages | Confluence | Notion, Google Docs, SharePoint, OneDrive, Obsidian |
| 🗺️ Diagrams | draw.io, Confluence whiteboards, Mermaid | Miro, Figma (FigJam) |
| ✅ Test cases | CSV, AIO (import file format) | Xray, TestRail, Zephyr |

Sources the skills can read: email, Slack or Microsoft Teams, Google Drive, SharePoint, OneDrive, Obsidian notes, Figma designs (read only), a code repository, or pasted text.

Each integration is an adapter in `adapters/`. Every adapter states what its tool cannot do and what the skills do instead. To add a tool, see [adapters/README.md](adapters/README.md).

## 📋 Requirements

- [Claude Code](https://code.claude.com). The one-line install below needs version 2.1.275 or later. Older versions can use the two-step install.
- Connectors for the tools you want to write to (optional). Without them, results are delivered as files.
- Python 3 (optional). The `test-cases` skill uses a standard-library script to check the CSV before import. Without Python, the skill builds the file itself and tells you that the script check did not run.

## 🚀 Installation

Install the whole plugin. Do not install a single skill folder: each skill reads the shared rules in `shared/` and its adapter in `adapters/` through relative paths, and a skill on its own loses both without any warning.

**Claude Code 2.1.275 or later**

```
/plugin install idea-to-delivery --marketplace voicekapp1-ux/idea-to-delivery
```

**Older versions of Claude Code**

```
/plugin marketplace add voicekapp1-ux/idea-to-delivery
/plugin install idea-to-delivery@idea-to-delivery
```

**Try it for one session without installing**

```
git clone https://github.com/voicekapp1-ux/idea-to-delivery.git
claude --plugin-dir ./idea-to-delivery
```

**Update or remove (in a terminal)**

```
claude plugin update idea-to-delivery@idea-to-delivery
claude plugin uninstall idea-to-delivery@idea-to-delivery
```

To check the install, run `/plugin` and look for Idea to Delivery under **Installed**. Other routes, including the Claude app and your organization's own marketplace, are in [INSTALL.md](INSTALL.md).

## ⚡ Quick start

1. **Try the samples.** The [samples](samples/) folder holds an invented team's notes, specification and backlog, with requests to paste. No tool needs to be connected, and it takes about two minutes.
2. **Set it up for your team.** Say "set up Idea to Delivery". Setup takes about five minutes: how you work, your jobs, your tools and your team. It suggests an answer for every choice, saves nothing until you approve the summary, and ends with a list of what you can now ask for. Say "show my setup" at any time to see it again.
3. **Start working.** For example:

```
Here's the transcript from today's refinement call. What did we decide?
Here are my notes from the refinement call. Draft a ticket.
Run a gap analysis on this spec.
Groom the backlog and tell me what's sprint-ready.
Write the test cases for ACM-507.
```

## 👥 The team profile

One file, the team profile, holds everything that is specific to your team: tools, boards, templates, cadence, owners and estimate scales. The skills hold the method and never contain team settings.

Setup saves the profile in one of these places. The skills look in this order:

1. `team-profile.md` or `.idea-to-delivery/team-profile.md` in your project folder
2. `~/.idea-to-delivery/team-profile.md` for all your projects

The profile is never saved inside the plugin folder, because an update replaces that folder. Adapters that you write for your own tools are kept next to the profile for the same reason. The fields are documented in [shared/team-profile.md](shared/team-profile.md).

## 🔒 Data and privacy

- The plugin contains instructions and one local script. It has no server of its own, no MCP servers, no hooks and no telemetry.
- Text you give to the plugin is processed by Claude under the terms of your own Anthropic account. It reaches other tools only through the connectors you have set up, and only after you approve the preview.
- Credentials are always masked. Other personal data is masked by default, and is kept only if you insist after one warning. The rule is in [shared/sensitive-data.md](shared/sensitive-data.md).

## 🛠️ Troubleshooting

**The plugin does not appear and there is no error.** Your organization may block skills-directory plugins through managed settings. Run `/status`. If `Setting sources` lists enterprise managed settings, use `--plugin-dir` or a marketplace that your organization allows. See [INSTALL.md](INSTALL.md).

**The wrong skill answers.** Another installed toolkit may do the same jobs. Skills are chosen by their descriptions, so two toolkits that both groom backlogs will compete for "groom the backlog". Enable only one of them at a time.

**A skill asks for setup.** No team profile was found in the places listed above. Say "set up Idea to Delivery", or copy `samples/team-profile.md` into your project to try the plugin first.

## 📁 Repository layout

```
.claude-plugin/    plugin manifest, and the marketplace file that makes this repository installable
skills/            one folder per skill: SKILL.md, plus references read only when a task needs them
shared/            the rules every skill follows, and the blank team profile
adapters/          how each job is done in each tool, and what that tool cannot do
samples/           an invented team to try the plugin on, with a finished ticket and its test cases
evals/             automated checks that the right skill answers and the rules hold
assets/            the icon
```

## 📚 Documentation

- [INSTALL.md](INSTALL.md): every install route, and troubleshooting
- [adapters/README.md](adapters/README.md): how each tool is used, and how to add your own
- [evals/README.md](evals/README.md): the automated checks and how to run them
- [CHANGELOG.md](CHANGELOG.md): changes in each version, and known gaps

## 🤝 Contributing

Bug reports, adapter test results and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before you open a pull request.

## 🛡️ Security

Do not report a security problem in a public issue. Use [private vulnerability reporting](https://github.com/voicekapp1-ux/idea-to-delivery/security/advisories/new).

## 🙏 Credits

- Created and maintained by Mohammad M. Elsaheb.
- The test-case writing approach was adapted from a QA skill by [@ahmedaltawaam](https://github.com/ahmedaltawaam), used with permission.

## 📜 License

Licensed under the [Apache License, Version 2.0](LICENSE). See [NOTICE](NOTICE) for attribution.

Claude and Claude Code are trademarks of Anthropic. Jira and Confluence are trademarks of Atlassian. Other product names are the trademarks of their owners. This project is independent and is not affiliated with or endorsed by any of them.
