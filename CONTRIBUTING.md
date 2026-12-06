# Contributing to Idea to Delivery

Thank you for your help. This page tells you how to make a change that we can merge.

## Before you start

- For a bug, open an issue. Tell us the skill, the tool (Jira, Confluence, export…), what you asked for, and what you got.
- For a new skill, a new adapter or a large change, open an issue first. Describe the job it does. Then we can agree on the approach before you do the work.
- For a security problem, do not open a public issue. Use [private vulnerability reporting](https://github.com/voicekapp1-ux/idea-to-delivery/security/advisories/new).

## How to send a change

1. Fork the repo and make a branch from `main`.
2. Make your change.
3. Run the evals (see below).
4. Add a line to `CHANGELOG.md` under the next version.
5. Open a pull request. Say what you changed and why.

All changes go to `main` through a pull request. A maintainer reviews each pull request before it is merged.

## The rules every change must keep

These rules are what make the plugin safe to use. We do not merge a change that breaks one of them.

- **Preview before every write.** The full ticket, page or file is shown first. Nothing is written until the user says yes.
- **Nothing invented.** No made-up rules, numbers, people or legal positions. A missing fact becomes TBD and a question for its owner.
- **Every rule traced to its source.** Each finding cites its page, clause or decision.
- **Only what the user asked.** Other changes go in the preview, never as a side effect.
- **Nothing deleted.** Retire tickets and mark pages as replaced.
- **Personal data masked.** Names, phones, emails and IDs are masked before they reach a ticket or page.

The full rules are in `shared/working-rules.md`.

## Where a change belongs

| You want to… | Change this |
|---|---|
| Change how one job is done | The skill in `skills/<name>/SKILL.md`, or its `references/` |
| Support a new tool | A new adapter: copy `adapters/_template.md` and fill in the five sections |
| Change a rule for all skills | `shared/` (talk to us in an issue first) |
| Fit the plugin to your team | Your team profile, not a skill |

**Nothing team-specific goes in a skill.** If you edit a skill to fit your own team, the setting most likely belongs in the team profile. Do not commit your own filled-in team profile.

**One skill, one job.** A skill does its job and hands the next step to the skill that owns it.

**New adapters start as beta.** An adapter is "tested" only after it has been used on a live account. Say in your pull request if you tested it live, and on which plan or version of the tool.

## Run the evals

From the folder that holds the plugin:

```
claude plugin eval ./idea-to-delivery --scaffold --allow-tools Write Edit --runs 1 --ablation none
```

This is the quick check (19 sessions). Use `--case <name>` to run one case. See `evals/README.md` for the full suite and what each case checks.

Grading is done by a model, so a case can fail by chance. Run a failed case again before you change the skill.

If you change a skill's description, run the evals. The description decides which skill answers a request.

If you add a skill or change a behaviour, add or update an eval case in `evals/`.

## Samples and test data

Use invented data only. Do not put real names, emails, phone numbers, customer data or company documents in `samples/`, `evals/` or a pull request.

## Licence

This project uses the Apache License 2.0. When you send a pull request, you agree that your contribution is licensed under the same licence (see Section 5 of `LICENSE`).
