# Analysis formats

Use these so every analysis looks the same and feeds the next skill without rework.

## Read coverage (first line of every analysis)

`Read: <source> (all 330 pages) · <source> (all) · <build> (all steps)`. If anything was not fully read, say which part.

## Process map

| # | Step | Actor | Trigger | Outcome | Gate / milestone | Source |
|---|---|---|---|---|---|---|

- Actors use the role names in the profile.
- Mark gates that block progress ("delivery held until the first payment").
- A diagram is optional and follows the table, never replaces it; diagram-builder draws it.

## Gap analysis: cases

| ID | Case | Status | Source / evidence | Next step |
|---|---|---|---|---|
| CASE-01 | Customer cancels after the merchant has signed | Answered | Draft contract, Art. 4 | Story candidate SC-03 |
| CASE-02 | Payment overdue during delivery | Partly | Draft contract, Art. 8 (no grace days) | Decision AD-02 |
| CASE-03 | Merchant stops trading mid-contract | Open | Not in sources | Legal input needed |

- **Status:** Answered (a source settles it) · Partly (say exactly what's missing) · Open (no source).
- IDs (CASE-01…, story candidates SC-01…, questions OQ-01…, decisions AD-01…) are local to the analysis and stay fixed once shared. New cases take the next number; removed ones stay struck through.
- Below the table, a count line: `Answered 20 · Partly 9 · Open 10 · Total 39`. It must match the rows.

## Coverage check

| Item | In the build? | In the code? | In the spec? | Notes / bug |
|---|---|---|---|---|

- Name the baseline (which environment, which version). Values: Yes · Partly (what's missing) · No · Conflicts (what differs).
- A difference between the build and the spec is a finding, not a fix: list it, don't choose.

## Decisions needed

| ID | Decision | Options | Recommendation | Who decides | Affects |
|---|---|---|---|---|---|

- Local IDs (AD-01…) during analysis, so they never clash with a real log. Agreed decisions take the next number in the log they belong to (`../../../shared/sources-and-decisions.md`). A local ID that travels into a ticket or page before then carries its source ("AD-02 in the Payments analysis, 12 Nov").
- Who decides comes from the profile's `escalate`.

## Open questions

Group by who must answer. Number them (OQ-01…), one question per line, with the case or decision it unblocks.

## Story candidates (for story-writer)

| ID | As a… | Outcome | Cases covered | Depends on |
|---|---|---|---|---|

- One outcome each. No backend / frontend splits.
- These are candidates, not tickets: story-writer writes the tickets with its own checks.
