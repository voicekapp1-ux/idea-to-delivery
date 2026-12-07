# Changelog

## Unreleased

Documentation and repository only: no skill, rule or adapter changed, so the plugin's version stays 0.3.1.

- **A rewritten README:** project status (what is tested and what is beta), requirements, update and uninstall, the team profile, data and privacy, troubleshooting, security and trademarks. The supported-tools table shows tested and beta tools apart.
- **A rewritten CONTRIBUTING.md:** local testing with `--plugin-dir`, validation, how to test a beta adapter, an adapter checklist, rules for the CSV script, a pull request checklist, and release steps.
- **Community files:** `SECURITY.md`, a code of conduct, issue templates for bugs and beta-adapter test reports, and a pull request template.
- **Removed `fz.csv` and `fz.json`,** scratch files from the CSV script's crash tests that were committed by mistake in 0.3.1.
- `INSTALL.md` written in a neutral voice; the eval commands run from the repository's root.

## 0.3.1 — tidied and hardened

A three-part review read every skill, shared rule, adapter, sample and eval against each other. No new features: the same plugin, saying the same thing everywhere.

**Safety**
- **Your own adapters are safe from updates.** An adapter setup writes for a new tool is saved in `.idea-to-delivery/adapters/` next to the profile (or under `~/.idea-to-delivery/`), never in the plugin folder an update replaces. Skills look there first.
- **One masking rule, in `shared/sensitive-data.md`.** Every skill points to it. Credentials are always masked; other personal data is kept only when the user insists, after one warning, and the preview says so.
- **No skill changes the profile silently.** A missing or wrong setting is offered with a before → after and a yes, like any other write. Skills now read the profile (team shape, sprint length, test quoting, estimate bands) instead of asking again.
- **The batch-restyle exception is written into the shared rules,** and each batch lists its tickets first.
- **Old diagram versions are kept,** never removed.
- **Test cases are suggested for import, never imported,** in every test adapter.

**One answer each**
- **Which skill starts:** story-writer owns every request for tickets; meeting notes and requirements-analysis say they don't. Release notes owns "what shipped", sprint reports the numbers. Page-writer lays out findings already made.
- **One gap-analysis table,** one list of decision statuses (Proposed, Decided, Revised, Retired) with how each skill shows them, and draft decision IDs that carry their source into tickets.
- **"Done" in a sprint report and "shipped" in release notes** are different on purpose, and both skills now say so.
- **Moving and retiring tickets** has its own previewed flow in story-writer, for any ticket, not just tests and duplicates.
- **Scrumban is its own value,** `cadence: scrumban`.
- **New profile settings:** `diagrams_location` and `brand_colours`; an optional `security` owner for security wording (the technical owner if not set); a `business` owner for scope decisions.
- **Handoffs:** every handoff a skill offers is in the shared table, and every row in the table is offered by its skill.

**Tools, samples and evals**
- The CSV script accepts ClickUp, Trello, Asana, monday.com and GitHub ticket IDs. The crash sweep still raises nothing (663 runs), and the CSV output is unchanged.
- draw.io and Confluence whiteboards fall back to Mermaid with no connector.
- The samples no longer contradict each other: the finished sprint has QA evidence and deployment dates, and the backlog sits in later sprints. A new `samples/story-ACM-507.md` gives the test-case eval a story with no worked answer to copy.
- **Fixed:** the requirements-spec eval could never have passed (a regex in double quotes turned `\b` into a backspace). The review found it by reading the case; the suite itself has still not been run. Two other eval patterns could match correct output; both are tighter. The setup evals share one tag.
- The finished example story names who agreed its 10-second limit, and its test cases follow the current title rules.

## 0.3.0 — meeting notes, release notes, and a lighter setup

- **New skill: meeting-notes.** Turns a transcript or rough notes into a short summary, decisions (who made them, the words said, the line they came from), open questions grouped by who must answer, actions with owners and dates only where they were said, requirement changes, assumptions and parked topics, then hands each to the skill that owns it. A decision counts as decided only when its owner made it in the meeting; otherwise it's proposed. Nothing is guessed: "owner: not named", "due: not said". Words that look misheard are flagged, never corrected.
- **New skill: release-notes.** Turns the tickets that actually shipped into customer notes (New, Improved, Fixed, in plain words) and a stakeholder update. Retired, merged-but-untested, unproven and unfinished work is listed apart with its reason, never dropped silently. Feature flags and release dates are asked, never assumed. Security fixes are held until their owner agrees the wording. Nothing is posted or sent by the skill.
- **Setup is lighter.** Its main instructions went from 20.7 KB to 8.8 KB: each card's exact questions and options moved to `skills/team-profile-setup/references/cards.md`, read as each step comes up. The flow, the safety rules and where the profile may be saved stay in the main file.
- **Setup asks who owns business and scope decisions,** next to platform, legal and technical, so meeting notes can name the owner of each decision.
- **Eight more evals (19 in all).** sprint-reports, page-writer and diagram-builder now have cases, so every skill is covered: the sprint report must not count a retired ticket, a merged-but-untested one or a sub-task's points as done; the page must stay a draft; the diagram must mark undecided paths TBD. Meeting notes and release notes each get a behaviour case, and a case that checks they stay quiet when they shouldn't start (an agenda; a changelog from git commits).
- **`samples/sprint-35.csv`:** one sprint with the classic counting traps, used by the sprint-report and release-notes evals and ready to try.

## 0.2.5 — Obsidian

- **Obsidian** for pages and as a source of notes (beta). Notes are plain markdown, so the page templates fit as they are, and Mermaid diagrams draw inside the note with no plugin. Works through an Obsidian connector or straight on the vault folder. The adapter carries the traps found in real vaults: a write overwrites an existing note without warning (so it always reads first), patched properties can come back as quoted text (so it re-reads), and settings under `.obsidian/` are never touched. Setup asks whether the vault is personal or shared, since a personal vault's pages aren't visible to the team.

## 0.2.4 — a cheat sheet when setup is done

- **A cheat sheet when you're done:** right after saving, a table of what you set up (your real tools, board and way of working) and what you can now say ("Draft a ticket from these notes", "What's sprint-ready?"), with a line for anything not connected yet. Say **"show my setup"** any time to see it again.
- **An optional quick-start guide file,** `idea-to-delivery-guide.md`, saved next to the profile (never on the Desktop) if you say yes on the review card. It's built from the profile and refreshed whenever the profile changes, so it never goes stale; a file of that name that setup didn't write is never touched.
- A new `show-my-setup` eval checks the cheat sheet comes from the saved profile, and that showing it changes nothing.

## 0.2.3 — setup as card-by-card onboarding

- **Setup is a short run of cards** instead of an interview: a welcome (what it does, about five minutes, nothing saved until you approve), six numbered steps (how you work and your jobs, your tools, sources and connections, your team, the details, review), then a first win. Every card shows where you are (`Step 2 of 6`), puts the recommended answer first, and stands on its own.
- **One click for most people:** "Use the recommended settings for the rest?" skips the detail questions.
- **Built for the card limits:** at most four questions a card and four choices a question. The eight jobs split into "Plan & write" and "Deliver"; long tool lists show what's connected and the most common, and name the rest under Other. Anything only you can type (roles, terms, names) comes as one short message with an example, not a card.
- **Review before saving:** a scannable summary, then "Save in this project", "Save for all my projects" or "Change something", with the full file attached where the card can show it.
- **Welcome back:** running setup again opens with your current profile and "Change something", and goes straight to the change when you've already said what it is.
- **No card support** (a plain terminal): the same steps as numbered text questions.
- The `setup-fresh` and `setup-existing` evals check the welcome and the straight-to-the-change update.

## 0.2.2 — one folder, one README

- **The repository is the plugin.** It used to hold a marketplace at the top and the plugin one folder down, in `plugins/idea-to-delivery/`, with a README in each. The marketplace file now sits next to `plugin.json` in `.claude-plugin/` and lists the plugin at `./`, so everything lives at the top of the repository. The install line is unchanged. Checked before the move: the official validator passes it, and a test install had all nine skills, the shared rules and the adapters.
- **One README.** The plugin's own README is merged into the front page: the folder guide is new there, and two rules that only the inner README had ("only what you asked", "decisions go to their owner") joined the list of what makes it different.
- **One `LICENSE`, one `.gitignore`.** Both had a second copy.
- **`INSTALL.md` corrected.** It said a marketplace must sit outside the plugin it lists. It doesn't: this repository is both. The section now explains how to install a fork, or list this plugin in an organisation's own marketplace by its GitHub repository.

## 0.2.1 — setup asks how you work; fewer files

- **Setup asks Scrum, Kanban or Scrumban first.** It used to ask only inside the delivery-reports questions, so a team that didn't pick that job was never asked, though the answer also decides estimates, where new tickets go and what grooming checks. Now it opens setup, a table shows what each answer changes, and the later questions follow from it: sprint length only for Scrum and Scrumban, WIP limits only for Kanban and Scrumban, and the estimates default to match. With a tracker connected, setup reads the board type (a Jira Scrum or Kanban board, Linear cycles, Azure DevOps iterations) and asks only if it disagrees with the answer. Scrumban teams get sprint reports plus the WIP and aging-items checks.
- **The eval suite went from 75 files to 21.** Each case is now one `case.yaml` holding its request and all its checks, instead of five or six files, 20 of them identical. The inputs are no longer copied into eight scripts: a short `inputs.sh` per case copies them from `samples/`, so each input exists once and the evals test the same files a newcomer tries. `setup-fresh` now also checks that setup asks how the team works first.
- **Fewer folders.** `examples/` moved into `samples/finished/`, next to the inputs it came from. The blank profile moved to `shared/team-profile-template.md`, and the second example profile is gone (`samples/team-profile.md` is the example). Eight top-level folders became six.
- **Fixed:** the profile template told you to save it "where the skills look (`shared/team-profile.md`)", which read like an instruction to save inside the plugin, where an update wipes it. It now says where to save it, and where not. Setup also sent unknown tools to the wrong step number.
- `PUBLISHING.md` removed from the repository: its steps are done.

## 0.2.0 — for any team, not just one

- **Licensed under Apache-2.0.** `LICENSE` and `NOTICE` replace `NOTICE.md`; anyone may use, change and share it. The plugin directory no longer refuses it.
- **Twelve more tools, all beta:** GitHub Issues, ClickUp, Trello, Asana and monday.com for tickets; Google Docs, SharePoint and OneDrive for pages; Miro and Figma (FigJam) for diagrams; TestRail and Zephyr for test cases. Figma design files are also read, never edited, for a story's screens and exact UI texts. Each adapter says what its tool can't do (no sprints in Asana, no description field in monday.com, a ClickUp merge that deletes the originals) and what the skills do instead. Setup offers them all.
- **The CSV script writes TestRail and Zephyr layouts.** A new `"format"` setting (`csv`, `testrail`, `zephyr`) writes each importer's own columns and priority names, and turns the profile's folder (`Payments->ACM-412`) into the tool's path form. The default `csv` output is byte-for-byte what 0.1.6 wrote. The crash sweep now covers the new fields too: 663 runs across the three formats, none raised (it caught one crash on the way, fixed before release).
- **Test cases are drafted, never imported, in every adapter.** The Xray adapter described creating Test issues directly, against the test-cases skill's own first rule; it now says the skill doesn't, and the new TestRail and Zephyr adapters say the same.
- **Kanban teams.** A new profile setting, `cadence: sprints | flow`. A flow team gets a flow report (throughput, cycle time at the 50th and 85th percentiles, work in progress, aging items, blocked time), forecasts as a range with a confidence instead of a date, and replenishment instead of capacity planning. Grooming checks WIP limits instead of sprint load, and teams that don't estimate get a right-sizing check instead of points. Setup never asks a flow team for a sprint length.
- **A requirements layer.** requirements-analysis can now write a formal specification: use cases, numbered functional (`FR-`) and non-functional (`NFR-`) requirements with source, priority and status, and a traceability matrix from source to requirement to story to test case. The matrix flags every broken link (a requirement with no story, a story that implements none, a requirement nobody tests). Tickets record `Implements: FR-…`; test steps that prove a requirement name it, so the matrix can be rebuilt from the tracker.
- **`samples/`:** an invented team's profile, refinement notes, a spec and a backlog, with requests to paste. A newcomer can see what it does in two minutes, with nothing connected.
- **Ready for GitHub** at `voicekapp1-ux/idea-to-delivery`: an icon, an author, the one-line install command in the README and INSTALL.md, and a marketplace layout for the repository.
- **The test-case approach is credited by name** to @ahmedaltawaam, in `NOTICE`, the README and the skill.
- **One more eval,** `requirements-spec`, for the riskiest new feature: requirements written only from what the source says.

## 0.1.6 — the script, checked properly

- **The CSV script really doesn't crash now.** 0.1.5 said it never raises, but it still crashed on a `story` that wasn't text (`"story": 412`) and on a `priority` that was a list or an object. Both are now reported like any other problem. This time the claim was checked: every field of the JSON was tried with every JSON type (165 runs). 0.1.5 crashed on 12 of them, 0.1.6 on none.
- **Azure DevOps work items are accepted.** The script only took keys like `ACM-412`, so a team on Azure DevOps (a supported tracker) had its export refused. It now also takes a work item ID like `1234`, and drops a leading `#`.
- **No Python, no dead end.** The test-cases skill now says which Python commands to try (including the Windows Store placeholder that only looks like Python), and how to build and check the CSV by hand when there is none, saying so in the reply.
- **`setup` is now `team-profile-setup`.** "Set me up" and "change my settings" also matched other toolkits' setup skills, so the wrong one could answer. Skills are picked by their descriptions, so this one now names Idea to Delivery and the team profile, and says what it is not for (setting up Claude itself, other plugins, a CRM). The phrase to start it is now **"set up Idea to Delivery"**. Anyone with a saved profile keeps it: only the skill's name changed, not where the profile lives.
- **An eval suite, in `evals/`.** Ten cases run with `claude plugin eval`. They check that the right skill answers each kind of request (and that setup stays quiet for someone else's "set me up"), and that the README's rules hold: a preview and a question before any write, unknowns left as TBD, customer data masked, nothing deleted. Every skill but sprint-reports and the two drawing and page skills has at least one case. `evals/README.md` says how to run them and what it costs. The suite loads cleanly; it has **not been run yet**, so the first run is its real test.
- Still open: whether `--plugin-dir` loads the zip as packaged. Not tested yet.

## 0.1.5 — third review

- **The last crash is gone.** Writing to a folder that doesn't exist, to a directory, or somewhere unwritable is now reported like every other problem. The script no longer raises on any input or output path tested.
- **Clearer messages for the wrong shape:** `"steps": "abc"` says steps must be a list, rather than claiming there are none. Same for `cases`.
- **`--plugin-dir` takes a `.zip`,** which may let people try it without unpacking. Noted in `INSTALL.md` as untested, because this zip has a folder at its root and the flag may expect the manifest there.
- **Added:** a plugin added to a claude.ai account syncs down to Claude Code as `@synced`, so one install covers both surfaces.
- **Added:** a short note on why every install route keeps `shared/` and `adapters/` — they live inside the plugin, and in-place and copied installs both keep them.
- The managed-settings paragraph now links to the documentation section it comes from, so the next person to check it doesn't have to go looking.

## 0.1.4 — second review

- **The script no longer crashes on a bad path or bad JSON.** A missing file, a directory, an unreadable file and invalid JSON are all reported with the reason. It now really does always report instead of raising, which 0.1.1 claimed too early.
- **One problem, one message.** A value of the wrong type used to produce a type error and then a second complaint that the field was empty.
- **The name-clash section said five and listed four.** It became four when `business-analyst` was renamed in 0.1.1; the count wasn't updated.
- **The `~/.claude/skills/` route now carries its caveat.** It is documented and it works, but an organization can block it through managed settings, in which case the folder is skipped with no error shown. `INSTALL.md` says how to spot that and what to use instead.

## 0.1.3 — setup never starts over

Setup had the rule ("changing an existing profile shows a before → after") but not the behaviour: nothing in the flow looked for a profile before asking. Running it a second time meant the whole interview again, and settings overwritten.

- Setup now looks for an existing profile first. Found one, it updates it and asks only about what changed or was left open. It never re-runs the interview.
- It never writes to a path without reading what's there first, and never replaces a file another tool wrote.
- Stated plainly: setup touches nothing but the profile — not other plugins or skills, not the team's tools, and nothing in the tracker or the docs tool.

## 0.1.2 — setup asks for everything

Setup was writing profiles the other skills couldn't work from. Ten settings the skills read were never asked for, including `tests_quoting`, added in 0.1.1 and left unwired.

- **Setup now asks by job.** A team that doesn't run sprints is never asked about sprint length; a team that doesn't write test cases never sees the importer question.
- **New step: connect what's missing.** It shows which tools are connected, finds a connector for each one that isn't, names the fallback where none exists, and records anything the user wants to add later. It never asks for a token: the user signs in.
- **New question: where requirements reach you from** (email, Slack, Drive, SharePoint, a repo). Analysis and tickets read their sources from there, so those connectors matter as much as the tracker.
- **Setup checks itself before writing.** A table maps each job to the fields it needs; anything still blank is asked for, and a field left open on purpose is written `ask when needed` so a later skill knows it was a choice.
- **Ten new profile fields:** `retired_status`, `estimate_bands`, `definition_of_ready`, `source_tags`, `page_style`, `owner`, `sprint_length`, `team_shape`, `tests_folder`, `qa_ticket`, plus `sources`.
- **`NOTICE.md`:** all rights reserved, private sharing only, until a licence is chosen.

## 0.1.1 — review fixes

Four bugs found in a review of 0.1.0, all of which would have bitten the first person to install it:

- **Install route.** Installing a single skill folder dropped its shared rules and its adapter without warning. `INSTALL.md` now gives one supported route per surface and says plainly that the folder goes in whole.
- **Team profile location.** Setup offered to save the profile inside the plugin's own folder, which an update would wipe. That option is gone, from setup and from the lookup order.
- **File delivery.** Three places named a tool that only exists in the Claude app. They now say to give the user the file in whatever way the session allows.
- **The CSV script** crashed on a value of the wrong type instead of reporting it. It now reports every problem at once, including type problems, and never raises.

Also:

- The CSV export has a `quoted` mode for teams whose importer handles quoted fields; `strict` stays the default. The comma rule is now the first thing the case-style guide says, so cases get written that way from the start.
- `business-analyst` is now `requirements-analysis`: it named a role, and this toolkit is built around the work. It also removes one name clash for anyone running a second toolkit.
- The marketplace file was removed from inside the plugin. A marketplace root is the folder that contains a plugin, not the plugin itself; `INSTALL.md` has the layout.

## 0.1.0 — first shareable version

- Nine skills: setup, requirements-analysis, assumption-mapping, page-writer, diagram-builder, story-writer, test-cases, backlog-grooming, sprint-reports.
- Onboarding that finds connected tools, asks a short list of questions, and writes the team profile.
- Adapters for Jira, Linear (beta), Azure DevOps (beta), Confluence, Notion (beta), draw.io, Confluence whiteboards, Mermaid, CSV, AIO, Xray (beta), plus an export fallback for every job.
- Shared rules: safety, sources and decisions, dependencies, UI language, glossary and roles.
- A worked example ticket and its test cases for an invented team.

## Known gaps

- **Most adapters are beta.** Linear, Azure DevOps, GitHub Issues, ClickUp, Trello, Asana, monday.com, Notion, Google Docs, SharePoint, OneDrive, Obsidian, Miro, Figma, Xray, TestRail and Zephyr were written from each tool's documentation and have not been run against a live account. Each takes about 15 minutes to check for someone who has the tool.
- **The eval suite has never been run.** It loads cleanly; its first run is its real test.
- **Not yet tested by anyone outside the team it came from.** Running setup as a stranger, in a project with no profile, is the test that matters most. `samples/` makes that a two-minute job.
- **Flow (Kanban) reports, the requirements specification, meeting notes and release notes are new** and have not been used on a real team's data yet.
