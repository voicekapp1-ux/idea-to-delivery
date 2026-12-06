# The ticket template

The profile's `template` picks one. The headings and their order are fixed once picked, so every ticket on the board looks the same and people can find what they need.

## `default-8`

```
**📖 Full Description / User Story:**

As a <role>, I want <goal>, so that <benefit>.
<extra context>

**🏢 Business Rules:**

- <rule>

**⚒️ Impacted Areas:**

- <area / module / service>

**🤝 Acceptance Criteria:**

- <criterion>

**🧪 QA Testing Scenarios:**

- **Scenario 1 – <name>:** Given <precondition>, when <action>, then <expected result>.
- **Scenario 2 – <name> (negative):** Given ..., when ..., then ...

**⚙️ Technical Specifications:**

- <API, data, integration or implementation notes>
- **Depends on <platform>:** <only when there are dependencies>

**🎨 Design / UI Mock-Up (Concept):**

- <link or description>
- <UI texts table, when 3 or more texts>

**📙 Notes:**

- Source: <page (section)> · Decisions: <decision IDs> · Implements: <requirement IDs, e.g. FR-014, NFR-004, when the team keeps a requirements specification>
- <notes>
- <change log, newest first, when updated>
- **Done when:** every scenario has QA evidence, or is marked ➜ Tested in a linked ticket.
```

## `lean`

For teams who want less. Four headings, same rules.

```
**User story:** As a <role>, I want <goal>, so that <benefit>.

**Rules and acceptance criteria:**
- <rule or criterion>

**Test scenarios:**
- **Scenario 1 – <name>:** Given ..., when ..., then ...

**Notes:** Source: <page> · <dependencies, gaps, done when>
```

## `own`

The team pasted their own headings into the profile. Keep them exactly, in their order. Everything else in this skill still applies: one outcome per ticket, testable criteria, numbered scenarios, sources cited, nothing invented.

## Writing rules, whichever template

- Keep every heading on every ticket. An empty section says `N/A`; an empty design section says `No attachment is available for this story`.
- Sort the user's notes into the right sections; keep their wording for business terms and names, using the profile's glossary.
- Write in the profile's `spec_language`. Translate the user's notes, **except UI texts**, which are copied exactly (`../../../shared/ui-language.md`).
- **Bug tickets:** replace the user story with `Steps to reproduce`, `Expected result`, `Actual result`, `Environment` (each `TBD` if not given). Keep the other headings. The "Done when" line is optional.
- **Task** without a user-facing goal: the first section may be a plain description instead of "As a…".
- Send the description in the format the tracker expects (markdown for most; see the adapter).
