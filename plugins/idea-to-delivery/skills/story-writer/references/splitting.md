# Splitting a story

Suggest a split when a story is 8+ points, has several separate goals, or a scenario needs more than one When or Then. The user decides.

## Ways to split (try in order; use the first that gives clean pieces)

| # | Split by | Example |
|---|---|---|
| 1 | Steps in the journey | Onboarding a company → (a) invite, (b) accept and set a password, (c) first sign-in |
| 2 | Rule variations | Approval: (a) one owner, (b) several owners with maker and checker |
| 3 | User types | Sign-in: (a) admin, (b) company user, (c) individual through SSO |
| 4 | Data or input variations | Payments: (a) fixed dates, (b) milestone-based |
| 5 | Happy path first, edge cases next | (a) sign the document, (b) reject with a reason and resend |
| 6 | Dependency boundary | (a) the part that works today, (b) the part waiting on another team |
| 7 | Unknown first | A short time-boxed spike to answer the question, then the real story |

## Never split by layer

Don't split into "backend" and "frontend" (or "API" and "UI") stories. Each piece includes all the work the user needs; teams track layers through their own sub-tasks.

- Exceptions: purely technical work with no user-facing part (a migration, a job, infrastructure) can be a **Task**, linked with Blocks to the story that needs it. A shared service several stories depend on can be its own story if it is described by what it lets users do.
- If the user asks for a layer split anyway, do it, note under Quality notes that the pieces can't be demoed or tested alone, and link them with Blocks.

## Check every split before the preview

- Each piece gives a user something they can see or use.
- Each piece can be built and tested on its own, **or** depends only on an earlier piece, linked with Blocks and ordered after it. Never on a later piece.
- Each fits the bands at 5 points or less.
- Together they cover the original: map every original rule and scenario to a piece, and list anything left over.
- Find what's missing: list the scenarios each piece needs, not only the ones carried over. New ones are marked "(draft)".

## In the tracker

- Link each piece to the original with the tracker's split or parent link (`links.md`).
- Ask what happens to the original: it becomes an epic, stays as the first piece, or is retired. Nothing happens to it without confirmation (hard rule 7).
- Preview the pieces with the several-tickets flow (`from-documents.md`, steps 6-9).
