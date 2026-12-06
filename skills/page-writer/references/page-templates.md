# Page templates

Keep section names and order; leave out a section only when it has nothing to say. A team with its own house style records it in the profile and that wins.

## Header table (every page)

A two-column table at the very top. Rows depend on the page type; always include Page type, Status, Owner.

| Row | Use |
|---|---|
| Module | Module and feature pages |
| Page type | Hub · Module overview · Feature · Decision log · Gap analysis · Coverage tracker · Process reference · Reference · Open legal questions · Build guide · Build report · API reference · Requirements specification (hub with Use cases, Functional requirements, Non-functional requirements and Traceability matrix pages; content and rules in `../../requirements-analysis/references/specification.md`) |
| Status | DRAFT FOR REVIEW (default) · APPROVED (only on the user's word) · RETIRED (with a link to the replacement) |
| Owner | The user, unless told otherwise |
| Part of | Link to the parent hub (child pages) |
| Covers / Source / Baseline | Hub and analysis pages: scope, main reference, what is built |
| Depends on | Other modules, the platform, integrations |
| Stories | Feature and module pages: ticket keys with links |
| Decisions | Decision IDs the page relies on |
| Last checked | When it was last checked against the code, the build or the sources |

When the team's UI language differs from the spec language, a short summary in the UI language goes under the header, so the people who use the product can read it.

## Hub page

1. In one minute (main reference, baseline, biggest gaps, decision counts)
2. Delivery phases: `Phase | Scope | Cases | Stories | Blocked by`
3. Pages: `Page | What it holds` (every child page, linked)
4. Source of truth: `Layer | Source of truth | Notes`
5. Next steps
6. Related pages

## Module overview

1. In one minute (what this module is the single reference for)
2. Core rules or meanings
3. Feature pages (list)
4. Screens with no design yet
5. Open items for this module, with the owner in brackets

## Feature page

1. In one minute
2. Rules (bold lead-in per rule)
3. Flow, one sub-section per story, numbered steps citing text IDs
4. Edge cases
5. UI texts table, then removals
6. Stories: `Story | Ticket | Summary`
7. Screens with no design yet

## Decision log

1. Decided / Decisions needed: `# | Decision | Unblocks | Owner | Status`. Bold source lead-ins in the Decision cell. Status: ANSWERED · DECIDED · ASKED, the page's names for the shared decision statuses (`../../../shared/sources-and-decisions.md`): ASKED is Proposed; ANSWERED and DECIDED are Decided, by an authority or by the product owner.
2. Open issues in a document or template: `# | Issue | Suggested resolution | Owner`, closed ones marked CLOSED.
3. Conflicts between sources: `# | Topic | Source A | Source B | Position`.
4. Unanswered questions, with the date asked.

## Gap analysis

1. Method line (what was checked against what) and an "Updated <date>" note explaining the tags.
2. Summary: `Area | Must | Should | Could | Total`, total row bold.
3. One section per area, in requirements-analysis's case table (`../../requirements-analysis/references/analysis-formats.md`): `ID | Case | Status | Source / evidence | Next step`, with a `Priority` column added on the page (MUST · SHOULD · COULD). Retired rows say RETIRED with the reason; out-of-scope rows say OUT OF SCOPE FOR NOW with the reason.

## Questions for the lawyer or regulator

Sections: rules (L1…: context, proposed answer, what it blocks, answer and date), our decisions for validation (V1…), for other parties, wording fixes (W1…). Answers move to the decision log once received.

## Build report

1. Summary (what was built, where, test results)
2. How to view each result
3. How to recreate it from scratch
4. Environment changes log
5. Open issues: for the owner / not built / known differences

## API reference

See `api-pages.md`.
