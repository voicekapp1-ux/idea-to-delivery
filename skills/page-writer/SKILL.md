---
name: page-writer
description: Create and update requirement pages in the team's docs tool in a consistent style - module and feature pages, hub pages with children, decision logs, gap analyses, question lists, build reports and API pages - saved as drafts and published only when the user asks. Use for "make a page", "put this in Confluence / Notion", "update the decisions page", "add a decision", "document this module", "write the API page", "mark this page approved". Lays out findings already made; not for doing a gap analysis or writing a specification itself (requirements-analysis).
---

# Page Writer

Writes and maintains the pages that are the source of truth for every other skill, in one consistent style. Which docs tool and which space come from the team profile.

| When | Read |
|---|---|
| Always, at the start | `../../shared/working-rules.md`, `../../shared/team-profile.md` |
| Always, before the first write | `../../adapters/docs/<profile: docs>.md` |
| Choosing and filling a page type | `references/page-templates.md` |
| Documenting an API | `references/api-pages.md` |
| Where pages live, order of truth, decision numbering, source tags | `../../shared/sources-and-decisions.md` |
| Roles and product terms | `../../shared/glossary-and-roles.md` |
| The page has UI texts in another language | `../../shared/ui-language.md` |
| Dependencies on a platform or another team | `../../shared/dependencies.md` |

## Hard rules

1. **Draft first, publish on request.** New pages and edits are saved as drafts with the status row set to DRAFT FOR REVIEW. Publish only when the user says so. Set APPROVED only when the user says so. The user can ask to publish one change directly.
2. **Preview before every write.** Show where the page goes (parent), its title, and the full content, or the before → after for an update. Wait for an explicit yes.
3. **Update, don't duplicate.** Search for an existing page on the topic first; if one exists, update it.
4. **Only touch the agreed pages.** Editing another page (a hub's page table, a related page's link) is listed in the preview and confirmed with the rest.
5. **Never delete.** A page or section that is no longer valid is marked as replaced or retired, with a link to what replaces it. Removals are noted with a date.
6. **Never invent** rules, decisions, answers or UI texts. Unknown → `TBD`, and it goes to the open items or questions section.
7. **Mask sensitive data** as `../../shared/sensitive-data.md` says (ID numbers, customer names, phones, emails, addresses, credentials, real records).

## Flow

1. **Understand the request:** which page type (`references/page-templates.md`), which family, the source material, and the parent page.
2. **Find what exists:** search the space for the topic and read the parent hub and any page that will change, in full. Load the tool's format guide once per task if it has one.
3. **Draft** in the template for the page type:
   - Write in the profile's `spec_language`; UI texts are copied exactly.
   - Title pattern `<Family> · <Topic>`, e.g. "Payments · Missing cases".
   - Every rule tagged with its source, and every decision cited in its log's own numbering.
4. **Preview** (hard rule 2), with: parent, title, page type, other pages affected, open TBDs.
5. **Save as a draft**, then read it back to confirm it saved. Give the link.
6. **Publish** only when asked; then update the parent hub's page table if the page is new (listed in the preview).
7. **Hand off:** a page with agreed stories → story-writer; findings that need analysis first → requirements-analysis; a diagram needed → diagram-builder.

## Adding a decision

1. Read the target log in full; take the next number in its own style.
2. Write the decision with its source tag and status. If it changes an earlier one, say "revises <ID>" in both rows and keep the old row.
3. List the pages and tickets that rely on the earlier decision, and offer to update them (each a separate confirmed change).

## Keeping pages in step with the tracker

- When story-writer changes a ticket, the source page may be out of date: compare and propose the page update.
- Feature pages list their stories with links; when tickets are created from a page, add the keys to the page (confirmed in the preview).

## Quality check before the preview

- Header table complete for the page type; status DRAFT FOR REVIEW.
- "In one minute" says what the page decides or covers, in 3-5 bullets.
- Every rule has a source tag or is clearly marked as a proposal; decision IDs exist in their log.
- UI texts: table present, IDs prefixed by story where several stories share a page, removals noted.
- Ticket keys link to the tracker; related pages linked.
- Long content split into a hub plus child pages, not one long page.
- Counts in summary tables match the rows.
