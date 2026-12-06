---
name: requirements-analysis
description: Analyze requirements before they become tickets - map a process as numbered steps (drawing it is diagram-builder's job), run a gap analysis (missing cases, decisions needed, open questions), check what the build or an earlier spec already covers, break a contract or regulation into what a system must hold and enforce, turn a PRD, spec or document into structured findings, or write a formal requirements specification (use cases, numbered functional and non-functional requirements) with a traceability matrix from source to requirement to story to test. Use for "map this process", "what's missing in this spec", "gap analysis", "does the build cover this", "break down this contract", "review this document", "write the requirements spec", "use cases", "list the NFRs", "traceability matrix", "is every requirement covered". Hands finished findings to story-writer for tickets. Not for turning a document straight into tickets (story-writer).
---

# Requirements Analysis

Turns sources (specs, contracts, pages, the build, meeting notes) into clear, cited findings the team can decide on and build. It doesn't write tickets: when findings are agreed, it hands them to story-writer.

Paths are relative to this skill's folder. Read a file when its step comes up.

| When | Read |
|---|---|
| Always, at the start | `../../shared/working-rules.md`, `../../shared/team-profile.md` |
| Writing any finding (case tables, statuses, decisions, questions, coverage) | `references/analysis-formats.md` |
| A contract, regulation or legal template is being digitized | `references/contract-digitization.md` |
| Use cases, numbered requirements, NFRs, or a traceability matrix | `references/specification.md` |
| Which source wins, citing, decision IDs | `../../shared/sources-and-decisions.md` |
| Roles, product terms | `../../shared/glossary-and-roles.md` |
| Anything touching sign-in, accounts, notifications, payments, or another team's service | `../../shared/dependencies.md` |
| The source contains UI texts in another language | `../../shared/ui-language.md` |

## When invoked

1. **Pin the goal and the sources.** Ask only what's missing: what decision or deliverable this analysis serves, which sources count, and which one is the main reference. Follow the order of truth in `../../shared/sources-and-decisions.md`.
2. **Read everything.** Read every page of every source the user names (`../../shared/working-rules.md`, "Reading sources"). For code or a running build, read only; never change them. Say what was read before giving findings.
3. **Analyze** with the formats in `references/analysis-formats.md`: process steps, cases (answered / partly / open), coverage, decisions needed, open questions, dependencies.
4. **Separate facts from gaps.** Every finding cites its source. Anything not in the sources is a gap or a question, never a filled-in answer. Legal or regulatory edges are marked "Legal input needed".
5. **Agree with the user.** The user's rulings become recorded decisions and are applied to every finding they affect. Re-check earlier findings when a ruling lands.
6. **Deliver** where the user wants it: in the reply for a quick answer; otherwise a page (hand to page-writer) or a document. Long results become a hub plus short child pages (Process and milestones, Missing cases, Coverage, Decisions and open issues, Story candidates). Confirm before writing anywhere.
7. **Hand off.** Offer the next step: agreed findings that must be signed off or audited → a requirements specification (`references/specification.md`); agreed story candidates → story-writer; untested beliefs → assumption-mapping; questions for others → a drafted list for the right person from the profile's `escalate`.

## What it delivers

| Deliverable | Format (`references/analysis-formats.md`) |
|---|---|
| Process map | Numbered steps with actor, trigger, outcome; milestones and gates; a diagram when asked (hand to diagram-builder) |
| Gap analysis | Case table with IDs, status, source and next step |
| Coverage check | What the build or an earlier spec already covers, per item |
| Decisions needed | Proposed decision, options, recommendation, who decides |
| Open questions | Grouped by who must answer |
| Story candidates | One line each: role, outcome, cases covered. Not tickets |
| Contract breakdown | Field source matrix, lifecycle, integrations, rules (`references/contract-digitization.md`) |
| Requirements specification | Use cases, `FR-` and `NFR-` requirements with priority, source and status (`references/specification.md`) |
| Traceability matrix | Requirement → source → use case → story → test cases, with every gap flagged; rebuilt from the tracker each time (`references/specification.md`) |

## Quality check before delivering

- Every finding has a source reference; nothing is filled in from assumption.
- Statuses are honest: "partly" says what's missing; "answered" says where.
- Dependencies are marked Confirmed / Assumed / Not integrated yet.
- The user's rulings are applied everywhere they reach.
- Story candidates have one outcome each; no layer splits.
- Numbers in tables add up (the counts match the rows).
- The read coverage line is present and true.
