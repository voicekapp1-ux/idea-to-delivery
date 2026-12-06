---
name: test-cases
description: Draft base manual test cases for a story in the team's style - one case per role, each step with its own expected result, happy, unhappy and edge coverage traced to the acceptance criteria - and export them as an importable CSV for QA to review. Also converts existing manual test cases into the same format. Use for "write test cases for ACM-412", "base cases for QA", "test cases CSV", "convert these test cases".
---

# Test Cases

Gives QA a reviewed starting set of cases for a story, in the form they already use, so they start from a draft instead of from zero. **QA owns the cases:** this skill drafts, QA reviews, edits and imports.

The case-writing approach was adapted from a QA skill by @ahmedaltawaam (https://github.com/ahmedaltawaam).

| When | Read |
|---|---|
| Always, at the start | `../../shared/working-rules.md`, `../../shared/team-profile.md` |
| Writing the cases (style, coverage checklist, roles) | `references/case-style.md` |
| Writing and checking the file | `../../adapters/tests/<profile: tests>.md` |
| Roles to cover, product terms | `../../shared/glossary-and-roles.md` |
| The story or screens have UI texts in another language | `../../shared/ui-language.md` |
| Checking cases against pages and decisions | `../../shared/sources-and-decisions.md` |
| What finished cases look like | `../../samples/finished/test-cases-ACM-412.md` |

## Hard rules

1. **Draft only.** Never create, import or edit cases in the test tool, and never run an import. The output is a file the user hands to QA.
2. **Preview before the file.** Show the cases as a table in chat and wait for a yes before writing anything.
3. **Never invent** behaviour, rules, error texts or UI texts. Unknown → `TBD` in the step, listed under Gaps. A case built on an assumption says so in its title: `[Role] (assumed) …`.
4. **The tracker and the docs tool stay untouched.** Attaching the file to a ticket, or creating the sub-task that asks QA to write the cases, happens only if the user asks, through story-writer's rules, listed under `Other tickets affected:` and confirmed.
5. **No personal data** in steps or data: masked or made-up values only. Test accounts are named by type ("a company with an unpaid subscription"), not by email.
6. **Code is read-only.** Read the build to get exact texts, statuses and refusals; never change it.

## Flow

### 1. Pin the story and the mode

- **Draft mode** (default): one story key → base cases.
- **Convert mode:** existing manual cases (a page, a spreadsheet, a pasted list) → the same cases in the team's format. Nothing is added or reworded beyond the format; anything that doesn't fit is listed.

### 2. Read the sources (say what was read)

- The story in full: user story, business rules, acceptance criteria, **numbered test scenarios**, UI texts table, notes, linked tickets and comments (developers often narrow the scope there).
- The page and decisions the story cites.
- The code, when the feature is built and a repo is available: endpoints, statuses, refusal codes, and the UI texts from the locale files.
- QA's existing cases on this story and linked stories, when they can be read. Use them for style and to avoid duplicates; never copy another story's cases as this one's.

### 3. Design the cases (`references/case-style.md`)

- Build the set the way QA does (typically 10 to 12 cases): role cases first, then topic cases for cross-cutting behaviour (sessions, direct links, unavailability, logging), then one security case when roles or access are involved.
- Every step has its own expected result; turn each behaviour a developer describes in the comments into a step.
- Cover happy, unhappy and edge paths, including the conditions QA always checks: several tabs, another browser or device, going back, an old token, several users at once.
- Walk the coverage checklist; mark what doesn't apply as N/A with a reason.
- Trace: every acceptance criterion and every scenario number maps to at least one case. A step that proves a scenario ends with its number, e.g. `(S3)`. A gap is added or listed, never left silent.
- Accepted limitations from the comments are expected as they are today and marked `— accepted limitation (<KEY>)`.

### 4. Preview

```
Story: <KEY> — <summary> | Mode: draft | convert
Read: <sources, and what was not read>
Cases: <n> (<steps> steps) | Folder: <where they will be imported>
Coverage: AC1 → C1, C3 · Scenario 4 → C2 · … | N/A: <dimension (reason)>
Known limits: <step → limitation, who accepted it, KEY>
Gaps: <TBDs, assumptions, unclear rules>

| # | Title | Priority | Steps |
| C1 | [Merchant] Check … | High | 4 |
…
<each case: numbered steps, each with its expected result>
```

Then ask: "Write the CSV?"

### 5. Write and check the file

- Build it with `scripts/build_test_csv.py` from the agreed cases (JSON in, CSV out); the script refuses a file most importers would reject.
- Set `"format"` from the profile's `tests`: `testrail` or `zephyr` for those tools, `csv` (the default) for everything else, AIO and Xray included. Pass the profile's `tests_folder` as `"folder"`; the script converts it to the tool's own path form. Pass the profile's `tests_quoting` as `"quoting"`.
- Run it with the first Python that works: `python3`, `python`, `py -3` (Windows), `uv run python`. On Windows, a `python3` or `python` that answers "Python was not found" is the Microsoft Store placeholder, not Python; try the next one.
- **No Python at all:** don't stop, and don't ask the user to install anything. Write the CSV yourself, following every rule in `../../adapters/tests/csv.md` (step 3), then check it as the script would: the same number of fields on every row, no character the mode forbids, a step and an expected result on every step row, UTF-8 without BOM, LF line endings. Say in the reply that the file was built without the script's check, and recommend the two-case scratch import before the real one.
- Name it `<KEY>-test-cases.csv` and give it to the user: send it where the session can send files, otherwise say exactly where it was written.
- First time for a team, or after a column change: suggest importing two cases into a scratch folder first.

### 6. Hand it to QA

- Offer to attach the file to the story, or to the sub-task the team uses for writing test cases, through story-writer. Everything that would change goes in one preview and needs an explicit yes.
- If an upload is blocked, say so and give the user the file to attach by hand.
- A case that shows a rule is missing or unclear → requirements-analysis or story-writer (update the story).
- Automation: steps quote the exact on-screen text, so an automated test can find the same elements. Offer an automation outline only when asked.

## Quality check before the preview

- Role cases are titled `[Role] <feature>` (one role per case, sub-roles as steps); topic cases have no prefix; the security case is `[<area>] Security / Server-side checks`.
- Every step has an expected result that can be checked (a visible text, a status, a refusal, a log line), never "works correctly".
- UI texts quoted exactly, from the story's table or the code.
- Every acceptance criterion and scenario is covered or explained, and each proving step carries its `(Sn)`.
- Every accepted limitation is marked and listed; nothing a story requires is expected to fail without that mark.
- Every role in the story is covered; roles the story excludes have a negative step ("is NOT displayed").
- Priorities follow risk.
- No personal data; no invented behaviour.
