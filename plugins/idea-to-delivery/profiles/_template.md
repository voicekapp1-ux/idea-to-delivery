# Team profile: <team or product name>

Copy this file, fill it in, and save it where the skills look (`shared/team-profile.md`). The `team-profile-setup` skill fills it in for you by asking.

```yaml
team: <name>

# Tools. Each one names an adapter in adapters/.
tickets: jira | linear | azure-devops | github-issues | clickup | trello | asana | monday | export
tickets_project: <project key or workspace>
tickets_boards:
  - <board name>: <how it picks issues: a label, a team field, or "all">
docs: confluence | notion | google-docs | sharepoint | onedrive | export
docs_space: <space, database or folder>
sources:                          # where requirements reach you from
  - <email | slack | drive | sharepoint | onedrive | figma | repo | attachments>: connected | not connected yet
diagrams: drawio | confluence-whiteboard | miro | figma | mermaid
tests: csv | aio | xray | testrail | zephyr
tests_quoting: strict | quoted   # quoted only after testing your importer
tests_folder: <where cases are imported, e.g. Payments->ACM-412>
qa_ticket: <the ticket or sub-task that asks QA to write cases, or "none">

# How the team writes things
template: default-8 | lean | own
estimates: points+time | points | sizes | none
estimate_bands: default | <your own bands>
retired_status: <the status meaning "no longer valid">
definition_of_ready: built-in | <your own>
source_tags: [Contract], [Legal], [Docs], [Decided n]
page_style: built-in | <your own>
spec_language: English
ui_language: <same, or the product's UI language>

# The product
roles:
  - <role>: <who they are>
glossary:
  - <term>: <meaning> (not: <what it is confused with>)
platform: <shared platform or core the product depends on, or "none">

# People and process
escalate:
  platform: <role or name>
  legal: <role or name>
  technical: <role or name>
decision_log: <where decisions live, and how they are numbered>
owner: <how you are credited on pages and tickets>
cadence: sprints | flow        # flow = Kanban: no sprints, work is pulled continuously
sprint_length: 2 weeks          # sprint teams
review_cadence: <flow teams: how often you review and refill, e.g. every 2 weeks>
wip_limits: <flow teams: limit per column, and which column means started>
team_shape: <roles and counts, e.g. 2 developers, 1 QA>

# Which jobs this team uses
jobs: [analysis, assumptions, pages, diagrams, tickets, test-cases, grooming, delivery-reports]
```

Notes

- No tokens or passwords here, ever.
- IDs that a tool can look up live (board ids, field ids, space ids) are not written down: the adapter resolves them when it runs.
- A field you'd rather decide later is written `ask when needed`, not left blank.
