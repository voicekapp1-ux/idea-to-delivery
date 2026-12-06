# Test cases as CSV

The default. A CSV most test tools import, and a spreadsheet opens.

**Status:** tested

## 1. Connect

Nothing to connect. Build the file with `../../skills/test-cases/scripts/build_test_csv.py`. It needs Python 3; where there is none, the test-cases skill (step 5) says how to build and check the file by hand.

`Story ID` takes the ticket the cases belong to, in the form its tracker uses: a key like `ACM-412` (Jira, Linear, ClickUp custom IDs), a number like `1234` (Azure DevOps, Asana, monday.com, GitHub; a leading `#` is dropped), a task or card ID like `86b1x2y3z` (ClickUp, Trello), or `owner/repo#12` (a GitHub issue in another repository).

## 2. Resolve live

Read the folder or suite from the profile's `tests_folder`. Ask once, the first time, which columns the team's tool expects. Offer to record anything new in the profile, with the user's yes.

## 3. Do the job

Default columns, in this order:

`Test Key, Title, Preconditions, Priority, Test Steps, Data for Steps, Expected Results, Story ID, Test Type, Component, Release, Test Case Status, Tags, Automation Status, Automation Key, Creator`

- **One row per step.** The case's first row carries the case columns plus its first step; each further step is its own row with only the step, data and expected-result columns filled.
- Every step needs both a step and an expected result, or most importers reject it.
- `Test Key` numbers the cases inside the file (1, 2, 3…); the tool assigns real keys on import.
- `Tags`: `base-draft`, so the team can find the drafted cases and clear the tag once reviewed.

**Two modes.** The script enforces both and refuses to write a file that breaks a rule.

| Mode | Commas and quotes | Use it when |
|---|---|---|
| `strict` (default) | Not allowed in any field | Always safe: the file needs no quoting, so every importer reads it the same way |
| `quoted` | Allowed, quoted properly | Only once the team has confirmed their importer reads quoted fields correctly |

Strict is the default because some importers mangle quoted fields, and a file that needs no quoting can't be mangled. The cost is writing cases without commas, which `../../skills/test-cases/references/case-style.md` explains how to do. Set the mode with `"quoting": "quoted"` in the JSON, and record the team's choice in the profile.

**In both modes:**

- No line break inside any field: most test-case importers split on them. A two-line step is joined with ` — `.
- UTF-8 without BOM, so non-Latin text survives. LF line endings.
- The same number of fields on every row, header included.
- Every value must be text. A number or a list is reported, not silently converted.

## 4. Verify

The script prints the case count, step-row count and column count. For a new team or after a column change, suggest QA imports two cases into a scratch folder first and checks: steps grouped under the right case, text readable, story linked, tag present.

## 5. What this tool cannot do

| The skill expects | CSV | What to do instead |
|---|---|---|
| Attaching the file to a ticket | Not by itself | The ticket adapter attaches it, or the user does |
| Rich text, screenshots | Plain text only | Describe what the screen shows; link the design |
| Knowing the cases imported cleanly | No feedback | Ask the user to check the importer's error file |
