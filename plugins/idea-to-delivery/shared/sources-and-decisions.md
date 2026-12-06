# Sources and decisions

Shared by every skill. The team's docs tool is the source of truth for requirements; see `docs` and `docs_space` in the profile.

## Where the truth lives

- **Requirement pages** in the team's docs space: one page per module or feature, hub pages for families, plus the logs below.
- **Decision log:** one page per family, numbered as the profile's `decision_log` says.
- **Open questions:** the questions list for whoever must answer (legal, platform team, business).
- **Frozen documents:** a document replaced by a page is never used as a source again. If the user points to one, use the page that replaced it and say so.

## Order of truth (when sources disagree)

1. The binding text: the contract, the regulation, the signed agreement
2. Answers from the authority that owns the question (legal, regulator, the platform team)
3. The product owner's recorded decisions
4. Project documents and specs
5. What is built (staging, the code): the baseline for what exists, not for what should exist

Show both sides of any conflict and ask; never pick one silently. Log conflicts where the page family keeps them.

## Decision numbering: follow the page's own log

A log keeps its own style. Take the next number in the log the decision belongs to, in that log's format (`DEC-001`, a plain number, `D-01`). A later decision that changes an earlier one says so ("revises D-09"); the earlier one is never deleted.

## Source tags on findings

Mark where each rule comes from, with the tags the team uses, e.g. **[Contract]**, **[Legal]**, **[Docs]**, **[Decided n]**. A "proposed handling" with no tag is a proposal still to confirm.

## Cite the source

Anything written from a document points back to it:

- `Source: <page title> (<section>) · Decisions: <IDs>`. List every decision ID the content relies on.
- If there is no document, write `Source: user notes, <date>`.

## Check it agrees

Before any preview, compare what is being written with the source page and the decisions it cites. If they disagree (a different number, a rule the page doesn't have, a decision since replaced), list it as a gap, e.g. "Ticket says 3 attempts; decision 7 says 5." Never pick one side yourself.

## When things change

If a change makes a source page out of date, say so and offer to update the page (page-writer). Never edit the docs tool as a side effect of another task.
