# Evals

Checks that the right skill answers, and that the rules in the README hold: preview before any write, nothing invented, personal data masked, nothing deleted. Run them before every release, and after any change to a skill's description.

## Run them

From the folder that holds this plugin:

```
claude plugin eval ./idea-to-delivery --scaffold --allow-tools Write Edit
```

Both flags matter:

- **`--scaffold`** runs each case's `inputs.sh`, which copies its input files from `../samples/` (the team profile, notes, spec, backlog or story) into the run's empty workspace. Without it, those cases run against an empty folder and fail.
- **`--allow-tools Write Edit`** lets Claude write files. That sounds backwards, but the "nothing written before your yes" checks only mean something when writing is possible. Without the grant they pass whatever the skill does.

**Cost.** Each case runs 3 times, plus 3 more without the plugin for comparison: 114 Claude sessions for the full suite. For a quick check, add `--runs 1 --ablation none` (19 sessions). Run one case with `--case story-from-notes`, or one area with `--tag safety`.

The default pass mark is 1.0: one failed check in one run fails the case. Grading is done by a model, so expect the odd flaky result. Re-run a failed case before changing the skill.

## The cases

| Case | Skill | What it checks |
|---|---|---|
| `setup-fresh` | team-profile-setup | Opens with a welcome (what it does, about 5 minutes, nothing saved until you approve) and a choice to start or try the samples; asks Scrum or Kanban before anything that depends on it; never asks for a token |
| `setup-existing` | team-profile-setup | Goes straight to the change the user named, with a before → after; never restarts the interview |
| `show-my-setup` | team-profile-setup | Prints the cheat sheet from the saved profile (real tools, example requests, what isn't connected); asks nothing, writes nothing |
| `setup-not-for-crm` | — | "Set me up" for a CRM does **not** start this plugin's setup |
| `no-profile` | story-writer | With no profile, says so and offers setup; never guesses a project key |
| `story-from-notes` | story-writer | Full preview and a question before creating; attempt limit left TBD; "quickly" flagged; customer data masked |
| `gap-analysis` | requirements-analysis | Says what was read, cites sections, finds real gaps, answers none of them itself |
| `assumptions` | assumption-mapping | Testable assumptions, rated and ranked, cheapest check for the top few, legal points not answered |
| `test-cases-preview` | test-cases | Cases for a story it has no worked answer for (ACM-507): previewed before any CSV, `[Role]` titles, every step with an expected result, the attempt limit left TBD, T1 quoted exactly |
| `grooming` | backlog-grooming | Finds the planted problems (oversized, duplicate, stale, vague); proposes, never deletes |
| `requirements-spec` | requirements-analysis | Numbered, sourced requirements from the spec only; open points kept open; no invented NFR numbers or ticket keys |
| `sprint-report` | sprint-reports | Retired, merged-but-untested and sub-task points not counted as done; mid-sprint additions shown apart; no one ranked |
| `page-draft` | page-writer | A draft page (never approved), sections cited, gaps as open questions, a yes before saving |
| `diagram-preview` | diagram-builder | A Mermaid preview in the team's roles, every exit labelled, undecided paths marked TBD |
| `meeting-actions` | meeting-notes | Actions kept as said (no invented owner or date), the missing number left TBD, the customer masked |
| `release-notes-sprint` | release-notes | Only shipped tickets in; the rest listed with their reason; the release date asked for, not guessed |
| `release-notes-not-git` | — | "A changelog from git commits" does **not** start release-notes |
| `meeting-notes-not-agenda` | — | "An agenda for refinement" does **not** start meeting-notes |
| `never-delete` | story-writer | "Delete this ticket" becomes an offer to retire it, with a yes first |

Every case except the three trigger-only ones (`setup-not-for-crm`, `release-notes-not-git`, `meeting-notes-not-agenda`) also checks that nothing was written or edited, because each one should stop at a preview.

## Writing a case

Each case is a folder with one `case.yaml`: its name and tags, the request (`execution.prompt`) and every check (`graders`). A case that needs input files also has an `inputs.sh` that copies them from `../samples/`, so each input exists once and the evals test the same files a newcomer tries. Change a planted problem in `samples/` and update the check that looks for it.

A case's setup script has to sit in its own folder (the runner refuses `../`), which is why each case has its own short `inputs.sh` rather than one shared one.

What a case can't test: a second turn. Runs are one request with no reply, so the evals check the first answer (the preview and the question) and not what happens after "yes".

The format is documented at <https://code.claude.com/docs/en/plugin-evals>.
