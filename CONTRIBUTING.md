# Contributing to Idea to Delivery

Thank you for helping. This guide explains how to report a problem, how to set up a working copy, and what a pull request needs before it can be merged.

## Ways to contribute

- **Report a bug.** Something did not work, or a skill broke one of the rules below.
- **Test a beta adapter.** Most tool integrations have not been run against a live account. A short report from someone who uses the tool is one of the most useful contributions. See [Testing a beta adapter](#testing-a-beta-adapter).
- **Improve a skill, an adapter or the documentation.**
- **Add an adapter** for a tool the plugin does not support yet.

## Before you start

- **Bugs:** open an issue. Include the skill, the tool (for example Jira, Confluence or the export fallback), the Claude Code version (`claude --version`), what you asked for, and what you got. Remove any real names, customer data or company content first.
- **New skills, new adapters and large changes:** open an issue first and describe the job it does. We agree on the approach before you spend time on the work.
- **Security problems:** do not open a public issue. Use [private vulnerability reporting](https://github.com/voicekapp1-ux/idea-to-delivery/security/advisories/new).

## Set up a working copy

1. Fork the repository and clone your fork.
2. Create a branch from `main`, for example `fix/story-writer-estimates` or `adapter/youtrack`.
3. Load your working copy into Claude Code for one session:

   ```
   claude --plugin-dir /path/to/idea-to-delivery
   ```

4. Try your change on the invented team in `samples/`. Copy the input files into an empty folder and open Claude Code there, as `samples/README.md` describes. Never use real team data.

If you also have the published plugin installed, disable it while you test, so that your working copy is the one that answers.

## The rules every change must keep

These rules are what make the plugin safe to use on real projects. A change that breaks one of them is not merged.

- **Preview before every write.** The full ticket, page or file is shown first. Nothing is written until the user says yes.
- **Nothing invented.** No made-up rules, numbers, people or legal positions. A missing fact becomes `TBD` and a question for its owner.
- **Every rule traced to its source.** Each finding cites its page, clause or decision.
- **Only what the user asked for.** Other changes go in the preview, never as a side effect.
- **Nothing deleted.** Tickets are retired and pages are marked as replaced.
- **Personal data masked.** Names, phone numbers, emails and IDs are masked before they reach a ticket or page.
- **Decisions go to their owner.** A skill drafts the question. It never answers a platform, legal, technical or scope decision itself.

The full rules are in `shared/working-rules.md` and `shared/sensitive-data.md`.

## Where a change belongs

| You want to | Change this |
|---|---|
| Change how one job is done | The skill in `skills/<name>/SKILL.md`, or its `references/` |
| Support a new tool | A new adapter: copy `adapters/_template.md` and fill in all five sections |
| Change a rule for all skills | `shared/`. Open an issue first. |
| Fit the plugin to your own team | Your team profile, not a skill |

Three design rules apply to every change:

- **Nothing team-specific goes in a skill.** If you edit a skill to fit your team, the setting belongs in the team profile. Never commit a filled-in team profile.
- **One skill, one job.** A skill does its job and hands the next step to the skill that owns it. If two skills could answer the same request, one of them must say that it does not.
- **A skill's description decides when it runs.** Claude chooses a skill by its description. A change to a description can take requests away from another skill or from another plugin, so run the evals after every description change.

## Adapters

### Adding an adapter

1. Copy `adapters/_template.md` into the right folder: `tickets/`, `docs/`, `diagrams/` or `tests/`.
2. Fill in all five sections: Connect, Resolve live, Do the job, Verify, and What this tool cannot do. The last section is required: a skill must never drop a value silently.
3. Mark the adapter **beta** under its title until it has been used on a live account.
4. Add the tool to the tables in `README.md` and `adapters/README.md`.
5. If setup should offer the tool, update `skills/team-profile-setup/references/cards.md`.

### Testing a beta adapter

Run two or three requests from `samples/README.md` against a test project in the tool, approve the previews, and check what was written. In the issue or pull request, say:

- which tool, and which plan or version
- which requests you ran
- what matched the adapter, and what did not (field names, missing fields, errors)

An adapter is marked tested only after a live run. Say in your pull request whether you tested live, and on which plan or version.

## Validate and test

Run these from the repository root before you open a pull request.

**1. Validate the manifests**

```
claude plugin validate .
```

**2. Run the evals**

The evals check that the right skill answers each kind of request and that the rules above hold. The quick check runs each case once, with no baseline run (19 Claude sessions):

```
claude plugin eval . --scaffold --allow-tools Write Edit --runs 1 --ablation none
```

- Run one case with `--case <name>`, or one area with `--tag <tag>`.
- The full suite, without `--runs 1 --ablation none`, runs 114 sessions. Run it before a release.
- Both `--scaffold` and `--allow-tools Write Edit` are necessary. `evals/README.md` explains why.
- The evals use your own Claude account and count against your usage limits.
- A model grades the results, so a case can fail by chance. Run a failed case again before you change the skill.

If you add a skill or change a behaviour, add or update a case in `evals/`. If you change a planted problem in `samples/`, update the eval that checks for it.

**3. The CSV script**

If you change `skills/test-cases/scripts/build_test_csv.py`:

- Use the Python standard library only.
- Keep the output of the default `csv` format byte-for-byte the same, unless the change is the purpose of the pull request.
- Keep the rule that the script reports every problem and never raises an exception. Test it with invalid input for each field.

## Test data

Use invented data only. Do not put real names, emails, phone numbers, customer data or company documents in `samples/`, `evals/`, an issue or a pull request.

## Writing style

Skills, references and documentation are written in plain, direct English. Match the tone and structure of the files next to the one you change. Use the same term for the same thing everywhere, and check `shared/glossary-and-roles.md` before you add a new term.

## Commits and pull requests

- Keep one logical change in each commit. Write the summary line in the imperative, for example "Add YouTrack adapter (beta)".
- Keep a pull request to one topic. Split a large change into several pull requests.
- Add a line to `CHANGELOG.md` under an "Unreleased" heading.
- In the pull request, say what you changed, why, and how you tested it.

All changes reach `main` through a pull request. A maintainer reviews each pull request before it is merged.

### Pull request checklist

- [ ] `claude plugin validate .` passes.
- [ ] The evals for the skills you changed pass, or the pull request explains each failure.
- [ ] No rule in [The rules every change must keep](#the-rules-every-change-must-keep) is broken.
- [ ] No real personal or company data is included.
- [ ] No team profile or local file is committed.
- [ ] `CHANGELOG.md` is updated.
- [ ] `README.md` and `adapters/README.md` are updated if a tool or skill was added.

## Releases

Maintainers make releases. The version follows [Semantic Versioning](https://semver.org). While the version is below 1.0, a minor version can change behaviour.

For each release:

1. Set the same version in `.claude-plugin/plugin.json`, the README version badge and the zip file name in `INSTALL.md` (if that install route stays), and rename the "Unreleased" heading in `CHANGELOG.md` to the new version.
2. Run `claude plugin validate .` and the full eval suite.
3. Tag the release commit (for example `v0.3.2`) and publish a GitHub release with the changelog section as its notes.

## License

This project is licensed under the [Apache License 2.0](LICENSE). When you submit a contribution, you agree that it is licensed under the same terms, as Section 5 of the license states. You also confirm that you have the right to submit it.

Do not add content copied from another project unless its license is compatible with Apache 2.0. If you add such content, name its source and license in your pull request so that it can be added to `NOTICE`.
