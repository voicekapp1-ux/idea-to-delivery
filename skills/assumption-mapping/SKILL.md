---
name: assumption-mapping
description: Surface and rank the risky assumptions behind a feature, flow or plan, and design the cheapest way to confirm each one before the team builds on it. Use for "what are we assuming here", "de-risk this before we build", "what could make this fail", or when platform behaviour, an integration, a legal point or user behaviour has not been confirmed.
---

# Assumption Mapping

Finds what must be true for a feature or plan to work, ranks those beliefs by risk, and proposes the cheapest check for the riskiest ones, before engineering time is spent.

| When | Read |
|---|---|
| Always, at the start | `../../shared/working-rules.md`, `../../shared/team-profile.md` |
| Assumptions about a platform, another team or a service not integrated yet | `../../shared/dependencies.md` |
| Roles and product terms | `../../shared/glossary-and-roles.md` |
| Recording outcomes as decisions or open points | `../../shared/sources-and-decisions.md` |

## The five risk types

| Type | The question | Example |
|---|---|---|
| **Value** | Will users want it and use it? | Merchants will send documents through the platform instead of by email |
| **Usability** | Can users do it without help? | A customer can review and accept on a phone in one sitting |
| **Viability** | Does it work for the business and the law? | The digital signature is enforceable; the regulator accepts the flow |
| **Feasibility** | Can we build it with what we have? | The system can calculate milestone payments; the team can deliver by the date |
| **Dependency** | Does something outside the team behave as we think? | The platform shares one session; it sends the email; the other service can store this |

Dependency assumptions come straight from `../../shared/dependencies.md`: everything marked **Assumed** or **Not integrated yet** is an assumption here.

## Process

1. **Ask what must be true** for the idea to succeed. If the idea is vague, ask a few targeted questions first (who, what problem, which flow, what deadline).
2. **List assumptions** across all five types, written so they can be proven wrong ("The platform rejects a duplicate phone number", not "the platform handles phone numbers").
3. **Score each:** Importance (High / Medium / Low) × Evidence (Strong / Some / None), naming the evidence that exists (ticket, page, decision, test).
4. **Rank** and pick the top 3-5: high importance with weak evidence first.
5. **Design the cheapest check** for each:
   - Ask the owner named in the profile's `escalate` (draft the question; don't send it)
   - Check the build or the code (read only)
   - A short spike ticket (hand to story-writer)
   - A clickable mockup shown to a few real users
   - Data already available: ticket history, usage, support tickets
6. **Set the rule before checking:** what result confirms it, what result disproves it, and what changes either way (scope, design, ticket, date).

## Output

1. **Assumption table:** `ID | Assumption | Type | Importance | Evidence | Priority`
2. **Top 3-5 to check:** each with the check, who does it, the effort, and when it's needed by.
3. **Decision rules:** confirmed → what happens; disproved → what happens.
4. **Hand-offs:** assumptions that change scope go to requirements-analysis (update the analysis) or story-writer (update or create tickets; a spike for a check). Agreed outcomes are recorded as decisions or open points through page-writer, with the user's confirmation.

## Rules

- Never present an assumption as a fact, and never invent evidence.
- Legal and regulatory assumptions are marked "Legal input needed"; never state a legal position yourself.
- Keep it short: a usable top 5 beats a list of 40.
