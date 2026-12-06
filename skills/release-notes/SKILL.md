---
name: release-notes
description: Turn the tickets that actually shipped into release notes and a stakeholder update, from real tracker data - customer-facing notes in plain language (New, Improved, Fixed) and an internal update on what shipped against the goal, what slipped and why, risks and known issues. Works from a sprint, a release or fix version, a date range, an epic or a list of keys. Use for "release notes", "what's new", "changelog for customers", "what shipped this sprint", "stakeholder update", "write the release announcement". Not for software changelogs generated from git commits or pull requests, app store listings, or say / do, velocity, capacity or flow metrics (sprint-reports).
---

# Release Notes

Turns finished tickets into two separate texts: notes for customers and users, in plain words, and an update for stakeholders inside the company. It reads the tracker and never writes to it. Only work that actually shipped goes in, every line traces back to its ticket, and nothing is posted, published or sent without the user's yes.

| When | Read |
|---|---|
| Always, at the start | `../../shared/working-rules.md`, `../../shared/team-profile.md` |
| Reading the tickets (read only) | `../../adapters/tickets/<profile: tickets>.md` |
| No ticket connector, or a pasted list or export | `../../adapters/tickets/export.md` |
| Writing the two texts | `references/formats.md` |
| Counting rules (retired, merged, done but unproven) | `../sprint-reports/SKILL.md`, `../sprint-reports/references/sprint-report.md` |
| Masking personal data | `../../shared/sensitive-data.md` |
| The notes quote UI texts | `../../shared/ui-language.md` |
| Role names, product terms, internal names | `../../shared/glossary-and-roles.md` |
| Citing pages and decisions | `../../shared/sources-and-decisions.md` |
| Saving the notes as a page | `../page-writer/SKILL.md`, `../../adapters/docs/<profile: docs>.md` |

## Hard rules

1. **Read only.** Never change a ticket (status, fix version, label, comment). A ticket that needs fixing goes to story-writer.
2. **Only what shipped goes in.** Shipped = in a done status, tested, with evidence, and released to users. These are not shipped: the profile's `retired_status`, cancelled or won't-do, "merged, not yet tested", done with no evidence (no "Tested in" key, no scenario evidence), and anything not done. Each goes under "Not in this release" with its reason. Nothing is dropped silently. This is stricter than a sprint report's Completed on purpose: a sprint report measures work finished; release notes promise what users have.
3. **Ask, never assume,** whether an item behind a feature flag is switched on, and whether an item was deployed when the ticket doesn't show it. Until the user answers, the item sits under "Waiting on you", not in the notes.
4. **Never invent** a benefit, number, date, customer impact or release date. Only what the tickets say or the user says. Unknown → `TBD`, listed under Gaps.
5. **Every line traces to its ticket key.** The internal update keeps the keys; the customer notes may drop them, but the preview always shows the mapping.
6. **Mask personal data** (`../../shared/sensitive-data.md`) before the preview. A bug "fixed for <CUSTOMER_NAME>" becomes the fix, never the customer.
7. **Security fixes** are described by outcome only: no exploit detail, endpoint or steps to reproduce. Flag each for `escalate`'s security owner (the technical owner if none is set); the customer notes stay marked `HOLD: security wording` until the user confirms that owner agreed the line.
8. **Nothing is sent.** Delivery is in the reply, as a draft page (page-writer's rules), or as a file to paste. Never post to Slack, Teams, email, a channel or a status page, unless the user explicitly asks and confirms the exact text and the destination.

## Flow

1. **Scope.** What to cover (sprint, release or fix version, date range, epic, list of keys), which audience (customer, internal, or both: ask if not said), the goal to report against (the sprint or release goal from the tracker, else ask), and the release date (ask; never take it from the sprint's end date).
2. **Pull the items** through the adapter: summary, type, status, resolution, fix version, labels, parent, description, acceptance criteria, comments, links, and the status history. Sub-tasks roll up into their parent, never a line of their own. With a pasted list or export, say which fields were missing.
3. **Sort every item** into In this release, Not in this release (with the reason), or Waiting on you (flag, deployment, or what it changes for users is unclear). Sort in code when there are more than a handful.
4. **Ask once.** Every open question in one message: flags, deployment, release date, unclear items. A ticket whose description doesn't say what changed for users → offer story-writer to fix the ticket; don't guess the change.
5. **Draft** the chosen texts with `references/formats.md`, in the profile's `spec_language`, with UI texts in `ui_language` copied exactly as shipped.
6. **Quality check**, then **preview** (below). Wait for an explicit yes; a reply that also asks for a change is not a yes.
7. **Deliver** the way the user picks: in the reply, as a draft page through page-writer (saved as DRAFT FOR REVIEW, published only on the user's word), or as a markdown file to paste.

## Preview

```
Scope: <sprint | version | dates | epic | keys> | Source: <tracker query | pasted list>
Audience: customer | internal | both | Release date: <date> | TBD
Read: <n items, all fields | fields missing>

In this release (<n>)
| Key | Summary | Section (New / Improved / Fixed / internal only) | Customer line |

Not in this release (<n>)
| Key | Summary | Why (retired · cancelled · merged, not yet tested · done, no evidence · not done) |

Waiting on you (<n>)
| Key | Question |

Security: <keys, owner from escalate | none>
Gaps / TBDs: <...>
Masked: <what was replaced | nothing>
Delivery: <in the reply | draft page in <docs tool> under <parent> | file <path>>

--- Customer notes ---
<text>

--- Stakeholder update ---
<text>
```

Leave out empty lines and any audience the user didn't ask for. Then ask "Use these notes?" and wait.

## Quality check (before the preview)

- Every key in scope appears in exactly one of the three tables; the counts match the rows.
- Every customer line maps to a key in "In this release", and holds no ticket keys, internal names (team, service, codename, the profile's `platform`) or jargon.
- Every benefit, number and date has a ticket or the user's words behind it; the rest is `TBD`.
- UI texts identical, character for character, to the ticket or design they came from.
- Every reason in "What slipped" cites the comment or ticket it comes from.
- Masking done; security lines flagged and held.

## Handoffs

| When | Hand to |
|---|---|
| A ticket's description is missing or doesn't say what changed | story-writer |
| The user wants points, say / do, carry-over or sprint statistics | sprint-reports |
| The notes should live as a page in the docs tool | page-writer (draft first; published on the user's word) |

## Rules

- **By team, never by person.** Neither text credits or blames an individual.
- **Say what the data can't show** (a fix version edited after the release, a flag state the tracker doesn't hold).
- **Write in plain words, short and scannable.** Long releases group the customer notes by area, not into one long list.
