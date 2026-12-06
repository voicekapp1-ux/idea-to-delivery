# Xray

**Status:** beta — written from Xray's documented import formats, not run against a live account.

## 1. Connect

Xray stores tests as Jira issues, so the Jira connector can read and create them, unlike AIO. Confirm with the team before creating anything: many teams want their QA engineers to own test issues.

## 2. Resolve live

| Needed | How |
|---|---|
| Test issue type | Usually `Test`; confirm in the project |
| Test steps field | A custom field on the Test issue (Action, Data, Expected Result) |
| Test sets / plans | How the team groups tests |
| Link to the story | Xray uses the "tests" link type |

## 3. Do the job

Two routes, in order of preference:

1. **CSV import**, same shape as the CSV adapter, with Xray's own column names. Safest: QA reviews before anything lands.
2. **Create Test issues** through the Jira connector, with the steps field filled and a "tests" link to the story. The test-cases skill only drafts (its hard rule 1): it never creates or imports cases in the tool, so it doesn't use this route either: QA creates them.

## 4. Verify

The skill creates nothing in Xray, so there is nothing of its own to read back. Ask QA to confirm the importer's result: steps saved in order, link to the story present, labels set.

## 5. What this tool cannot do

| The skill expects | Xray | What to do instead |
|---|---|---|
| A single test-case file | Tests are Jira issues | Use CSV import, or accept one issue per case |
| A `base-draft` tag the team clears later | Labels work the same way | Use a Jira label and say so in the preview |
