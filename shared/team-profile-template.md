# Team profile: <team or product name>

The blank profile. The `team-profile-setup` skill fills it in for you by asking; to do it by hand, copy this file, fill it in, and save it as `team-profile.md` in your project folder or as `~/.idea-to-delivery/team-profile.md`. Never inside this plugin's folder: an update replaces it. A filled-in example: `../samples/team-profile.md`.

```yaml
team: <name>

# Tools. Each one names an adapter in adapters/.
tickets: jira | linear | azure-devops | github-issues | clickup | trello | asana | monday | export
tickets_project: <project key or workspace>
tickets_boards:
  - <board name>: <how it picks issues: a label, a team field, or "all">
docs: confluence | notion | google-docs | sharepoint | onedrive | obsidian | export
docs_space: <space, database or folder>
sources:                          # where requirements reach you from
  - <email | slack | drive | sharepoint | onedrive | obsidian | figma | repo | attachments>: connected | not connected yet
diagrams: drawio | confluence-whiteboard | miro | figma | mermaid
diagrams_location: <Miro board, FigJam file or whiteboard parent page; leave out for draw.io and Mermaid>
brand_colours: built-in | <your palette: fill and stroke per meaning>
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
  business: <who decides business and scope questions, e.g. the product owner>
  technical: <role or name>
  security: <optional; who agrees security wording; the technical owner if left out>
decision_log: <where decisions live, and how they are numbered>
owner: <how you are credited on pages and tickets>
cadence: sprints | scrumban | flow   # sprints = Scrum; scrumban = sprints with WIP limits; flow = Kanban, work pulled continuously
sprint_length: 2 weeks          # sprint teams
review_cadence: <flow teams: how often you review and refill, e.g. every 2 weeks>
wip_limits: <Kanban and Scrumban: limit per column, and which column means started>
team_shape: <roles and counts, e.g. 2 developers, 1 QA>

# Which jobs this team uses
jobs: [analysis, assumptions, pages, diagrams, tickets, test-cases, grooming, delivery-reports]
```

Notes

- No tokens or passwords here, ever.
- IDs that a tool can look up live (board ids, field ids, space ids) are not written down: the adapter resolves them when it runs.
- A field you'd rather decide later is written `ask when needed`, not left blank.
