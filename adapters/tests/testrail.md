# TestRail

Test cases imported into a TestRail suite through its CSV import wizard.

**Status:** beta — written from TestRail's documentation, not run against a live account.

## 1. Connect

TestRail has no official MCP server. The output is a CSV a person imports, built with `../../skills/test-cases/scripts/build_test_csv.py` and `"format": "testrail"`, which writes the columns below. (Community MCP servers and TestRail's API can create cases directly. The test-cases skill only drafts (its hard rule 1): it never creates or imports cases in the tool, so it doesn't use this route. QA imports the file.)

## 2. Resolve live

| Needed | How |
|---|---|
| Suite and section | Read the profile's `tests_folder`; if missing, ask once and offer to record it, with the user's yes. Sub-sections in the Section column are written `Parent > Child` |
| Template | **Test Case (Steps)** (separated steps), chosen in the wizard's first screen |
| Priorities, types | The script writes TestRail's default priorities (`Highest` → `Critical`); a team with its own priority names maps them in the wizard. Type is left blank for the wizard's default |

## 3. Do the job

Wizard: Import → upload → File Encoding **UTF-8**, delimiter comma, header row on, template Test Case (Steps) → **multi-row layout**, "column to detect new test cases" = Title → map → preview → Import. Save the configuration file it offers and reuse it.

Header names are free: the wizard maps each column to a field. Use these, in this order:

| Column | Maps to | Required |
|---|---|---|
| Title | Title | Yes, first row of each case only |
| Section | Section | No (otherwise the "Import to" section). The script turns the profile's `Payments->ACM-412` into `Payments > ACM-412` |
| Type | Type | No |
| Priority | Priority | No |
| References | References (the story key) | No |
| Preconditions | Preconditions | No |
| Step | Steps (Step) | Every row (our rule) |
| Data | Steps (Additional Info), if the mapping screen offers it | No |
| Expected Result | Steps (Expected Result) | Every row (our rule) |

TestRail itself requires only Title, plus any field the instance marks required.

- **One row per step.** Row one carries the case fields and step 1; each further row only Step, Data, Expected Result, with Title empty.
- TestRail says it reads "all typical CSV variants"; quoting and line breaks inside fields are not documented. Use strict mode until a scratch import proves otherwise; never put line breaks in a field.

## 4. Verify

Suggest QA imports two cases into a scratch section first. In the wizard's preview, they check the case count and that steps sit under the right case. If the "ignore rows without a valid title" option drops step rows, untick it.

## 5. What this tool cannot do

| The skill expects | TestRail | What to do instead |
|---|---|---|
| A `base-draft` tag | No standard tag column | Check the mapping screen for a labels field; else note it in the hand-off |
| Test Data per step | Steps (Additional Info) may not exist | The script writes a separate Data column: map it to Additional Info, or, if that field doesn't exist, leave it unmapped and tell QA the data needs adding to the step |
| Steps in one cell | Only in the Text template, losing per-step results | Keep Test Case (Steps) |
| Files over 10 MB | Rejected | Split by section |
