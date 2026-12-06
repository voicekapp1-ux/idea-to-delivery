# AIO Tests

**Status:** tested for the file format

## 1. Connect

AIO is not reachable through the Jira connector. This adapter produces the import file; a person imports it. Cases already in AIO can only be read in the browser, with the user's permission.

## 2. Resolve live

| Needed | How |
|---|---|
| Folder | Chosen during import. A hierarchy uses `->`, e.g. `Payments->ACM-412` |
| Story key | The ticket adapter's project. A key that doesn't exist, or is in another project, fails with "Story not found" |
| Existing cases | Only by reading AIO in the browser, if the user allows it; use them for style and to avoid duplicates |

## 3. Do the job

Use the CSV adapter's columns and rules; AIO's importer is what they were written for.

- AIO → Cases → **Import cases** → File (Classic and BDD) → upload `.csv` or `.xlsx`.
- The first non-empty row is the header row. Headers matching AIO field names map themselves; the person importing can change any mapping.
- Required: a case key and a Title. Every step needs a step and an expected result, or that step fails with "Mandatory data is missing for the Test Step".
- Errors: Jobs tab → "Download Error File", fix, "Re-Import Error File".

## 4. Verify

Suggest QA imports two cases into a scratch folder first, then the rest, and ask them to confirm: steps grouped under the right case, text readable, story linked, `base-draft` tag present.

## 5. What this tool cannot do

| The skill expects | AIO | What to do instead |
|---|---|---|
| Writing cases directly | No connector | Produce the CSV; the team imports it |
| Reading existing cases | Browser only | Read in the browser with permission, or work from the story |
| A notes field per case | None in the import template | Put open points in the ticket that asks QA to write the cases |
