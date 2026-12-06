# Zephyr

Test cases for Zephyr Scale (now sold as Zephyr, for Jira Cloud by SmartBear), imported from CSV. Zephyr Squad, the legacy app, differs: see the end.

**Status:** beta — written from Zephyr's documentation, not run against a live account.

## 1. Connect

Zephyr Scale cases are not Jira issues, so the Jira connector can't create them. The output is a CSV a person imports (Test Cases → More → Import from File → Excel CSV), built with `../../skills/test-cases/scripts/build_test_csv.py` and `"format": "zephyr"`, which writes the columns below. (SmartBear's MCP server, `@smartbear/mcp`, can create cases directly on Standard and Advanced plans. The test-cases skill only drafts (its hard rule 1): it never creates or imports cases in the tool, so it doesn't use this route. QA imports the file.)

## 2. Resolve live

| Needed | How |
|---|---|
| Folder | A `Folder` column, `/`-separated; the script turns the profile's `Payments->ACM-412` into `Payments/ACM-412`. Missing folders are created |
| Story | `Coverage` takes Jira issue keys; a key that doesn't exist is skipped with a warning |
| Status, priority, labels | The script writes Status `Draft`, Zephyr's default priorities (`Medium` → `Normal`, `Highest` → `High`) and the `base-draft` label; anything else is matched in the wizard's Data Mapping step |

## 3. Do the job

Wizard settings: File Encoding UTF-8, delimiter comma, "This row contains the field names" on. Map each column to the field of the same name:

| Column | Required |
|---|---|
| Name | Yes, first row of each case only |
| Objective | No |
| Precondition | No |
| Folder | No |
| Status | No |
| Priority | No |
| Labels | No |
| Coverage | No (the story key) |
| Test Script (Steps) - Step | Every row (our rule) |
| Test Script (Steps) - Expected Result | Every row (our rule) |

- Also importable: Component, Owner (a Jira account ID), Estimated Time. Unmapped columns are dropped.
- **One row per step:** row one carries the case fields and step 1; further rows only the step columns, Name empty (SmartBear community guidance, not the docs page: test with two cases).
- Never map `Test Script (Plain Text)` alongside the Steps fields.
- Step, Expected Result, Objective and Precondition may hold line breaks and HTML; Name is one line. Keep no line breaks anyway (strict mode). The Server/DC docs escape a double quote with a backslash, not `""`: avoid double quotes even in quoted mode.

## 4. Verify

Suggest QA imports two cases into a scratch folder and reads the Results stage warnings, checking steps grouped under one case, Coverage linked, labels set.

## 5. What this tool cannot do

| The skill expects | Zephyr | What to do instead |
|---|---|---|
| Test data per step | Not in the import field list | The script adds it to the end of the step: `Choose month (data: March 2026)` |
| Updating cases by CSV | Import only creates new cases | QA edits them in Zephyr |
| Several story keys | Coverage is comma-separated, so it needs quoting | One key per case in strict mode |

**Zephyr Squad:** tests are Jira issues of type Test, so the story link is a Jira issue link (`../tickets/jira.md`). Steps come in only through Zephyr's own importer, not Jira's CSV import; it groups rows into tests by a discriminator (empty row, ID change or name change). Column names: check the importer's mapping screen.
