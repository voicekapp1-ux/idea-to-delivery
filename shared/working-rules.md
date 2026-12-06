# Working rules

Shared by every skill in this plugin. Each skill adds its own detail; none may weaken these.

## Safety

1. **Confirm before writing anywhere.** Show what will be created or changed (the ticket tool, the docs tool, a drive, chat, email) and wait for an explicit yes. A reply that also asks for a change is not a yes. The one exception: a layout-only restyle of many tickets, once the user agrees to batch mode (story-writer's `update-mode.md`), where each batch lists its tickets before it is applied and is checked after.
2. **Never invent** rules, numbers, people, links, UI texts, legal positions or platform behaviour. Unknown → `TBD`, listed as a gap or open question.
3. **Only touch what was asked.** Anything else that would change (another ticket, another page) is listed and confirmed with the rest. Suggestions about other items come after the main work, never as side effects.
4. **Never delete.** Retire instead: a ticket moves to the team's retired status, a page is marked as replaced and links to what replaces it.
5. **Mask sensitive data** before showing or writing anything: ID and document numbers, customer names, phones, emails, addresses, credentials, real production records. The table, and the one exception (a user who insists on a real value that isn't a credential), are in `sensitive-data.md`.
6. **Decisions above your level** (technical direction, platform behaviour, legal positions) go to the right person. Name who, and offer to draft the question; never answer for them.

## Reading sources

- **Read the whole source.** For long documents (a spec, a contract, a 300-page PDF), read every page, not a search or a sample. Say what was read: "Read all 330 pages" or "Read pages 1-120; 121-330 not yet". Never present a partial read as complete.
- **Cite where each finding comes from:** page, section, clause or article, ticket key, or decision ID.
- **Order of truth:** follow `sources-and-decisions.md`. When two sources disagree, show both and ask.

## The team profile

Every skill reads the team's settings before it starts: which tools, which template, which roles, which estimates. See `team-profile.md`. No profile yet → run the `team-profile-setup` skill first.

**Adapters:** a team's own adapter, for a tool this plugin doesn't cover, lives outside the plugin, where an update can't wipe it (`team-profile.md`, "Your own adapters"). Wherever a skill reads `adapters/<job>/<tool>.md`, look for the team's own copy first.

**No skill changes the profile silently.** A setting that is missing or turns out wrong is offered to the profile with a before → after and the user's yes, like any other write.

## Handoffs between skills

Each skill does one job and hands the next step to the skill that owns it. Offer the handoff; don't do the other skill's job inline.

| From | When | Hand to |
|---|---|---|
| requirements-analysis | Findings are agreed and ready to build | story-writer (tickets) |
| requirements-analysis | A finding rests on an untested belief | assumption-mapping |
| requirements-analysis | Findings, a specification or a traceability matrix should live on a page | page-writer |
| requirements-analysis | A process map or scenario needs a diagram | diagram-builder |
| assumption-mapping | A validated assumption changes scope | requirements-analysis or story-writer |
| story-writer | A ticket change makes a source page out of date | page-writer (update the page, as a draft) |
| story-writer | A story is agreed and QA needs cases for it | test-cases |
| story-writer | A story that already has cases changed, so the cases may need redrafting | test-cases |
| story-writer | An open belief sits behind a ticket (platform behaviour, an integration, a legal point) | assumption-mapping, or a spike ticket |
| page-writer | A page holds agreed stories | story-writer |
| page-writer | Findings on the page need analysis first | requirements-analysis |
| page-writer | A page section needs a new or updated diagram | diagram-builder |
| diagram-builder | A saved diagram must be linked or versioned on its page | page-writer |
| test-cases | Writing cases shows a rule is missing or unclear | requirements-analysis or story-writer |
| test-cases | The CSV should be attached to the story or the QA sub-task | story-writer (preview, then a yes) |
| backlog-grooming | A proposed change is confirmed (estimate, split, link, retire) | story-writer's flows |
| backlog-grooming | A story is unclear at the business level, not just badly written | requirements-analysis |
| backlog-grooming | A readiness gap is an unconfirmed belief | assumption-mapping |
| sprint-reports | Capacity planning needs the ready list | backlog-grooming |
| sprint-reports | Moving tickets into or between sprints is confirmed | story-writer's flows |
| sprint-reports | The retro or report shows a recurring requirement problem | requirements-analysis or story-writer |
| sprint-reports | The finished work should become release notes or a stakeholder update | release-notes |
| release-notes | A shipped ticket's description is missing or doesn't say what changed for users | story-writer |
| release-notes | The update needs points, say / do, carry-over or sprint statistics | sprint-reports |
| release-notes | The notes should live as a page in the docs tool | page-writer (draft first; published on the user's word) |
| meeting-notes | Story candidates or requirement changes are ready to write up | story-writer |
| meeting-notes | A requirement change needs analysis first | requirements-analysis |
| meeting-notes | A belief was voiced in the meeting but not confirmed | assumption-mapping |
| meeting-notes | Decisions should go in the log, or a meeting or feature page needs updating | page-writer |
| meeting-notes | A process was sketched in the meeting | diagram-builder |
| team-profile-setup | The first win: notes to turn into a ticket, or a document to analyse | story-writer, or requirements-analysis |
| any | Results should live in the team's docs tool | page-writer (draft first; published on the user's word) |

## Output style

- Short and scannable: tables for lists of items, plain words, no padding.
- Write in the team's spec language (profile). UI texts are copied exactly in their own language (`ui-language.md`).
- Long results become a hub plus short parts, not one long page.
