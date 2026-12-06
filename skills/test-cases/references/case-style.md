# Writing the cases

## Write for the file format, from the first draft

By default the cases are exported as a CSV with no quoting at all, so **no comma and no double quote may appear inside any field**: not in a title, a step, a data value or an expected result. That sounds fussy, and it is the reason imports work first time into strict importers.

Write that way from the start rather than fixing it at export:

- Use semicolons where you would use a comma: `Open the page; pick March; click Download`.
- Split a sentence that needs a comma into two steps, or into the step and its expected result.
- Quote screen text with guillemets «...», never with double quotes.
- A step with two parts (what is checked, then how) joins them with ` — `, since a CSV field holds no line break either.

If the team has confirmed their importer reads quoted fields correctly, they can set `"quoting": "quoted"` in the export and use commas and quotes freely. Line breaks stay out in both modes. Read the profile's `tests_quoting`; if it's missing, ask once and offer to record it, with the user's yes. Say which mode the preview is written for.

## The set of cases for a story (typically 10 to 12)

1. **Role cases first:** the story's main action once per role, titled `[Role] <feature or action>`.
   - Sub-roles of the same role are **steps** in that case, not new cases (an admin and an employee of the same company, or "while the other app is open in another tab").
2. **Topic cases next:** cross-cutting behaviour, no role prefix, titled by the topic:
   - states and failures: `Expired or invalid session`, `Service unavailable`, `Old session`
   - access paths: `Direct link redirection`, `Access by URL after signing out`
   - visibility: `Action visibility`
   - logging and audit: `Event logging`
3. **One security case** when roles or access are involved: `[<area>] Security / Server-side checks` (a hidden control forced from the browser, a direct URL used by a role without permission, the check done server-side on every load, an old token replayed).

## Steps

- **2 to 5 steps per case** (up to 8 when a role has many sub-roles).
- A step names **what is checked**, then **how**, when the how is not obvious:
  `Expired session when opening the portal — Click «Contracts»`
  (A CSV cannot hold line breaks, so join the two parts with ` — `.)
- Several triggers with the same result share one step: `Refresh the page; use the direct link; open several tabs` → `Nothing is logged`.
- Include the hard-to-see conditions QA always covers: several tabs, another browser or device, going back after signing out, replaying an old token, several users at the same time.

## Scenario numbers (traceability)

The ticket numbers its test scenarios and the team refers to them. End each step that proves a scenario with its number: `… is NOT displayed (S3)`. Put it on the step, in the expected result, so it survives the import whatever the tool does with tags. A step that proves no numbered scenario has none. When the story lists the requirements it implements (`Implements: FR-014`), a step that proves one directly names it the same way, `(FR-014)`, so the traceability matrix can find it. The preview's coverage line still maps every scenario to its cases.

## Accepted limitations

When the ticket's comments show a known gap that someone with the authority accepted for now, the case still expects today's behaviour, but its expected result ends with `— accepted limitation (<KEY>)`. Mark only what the comments show was accepted, and by whom; a later comment may have fixed it. List every such step under "Known limits" in the preview, so the case is revisited when the limitation is fixed. A gap nobody accepted is not a limitation: it is a bug, and the case expects the story's behaviour.

## Data

Almost always `-`. Put test data here only when the step needs a specific value; made-up or masked values only.

## Expected results

Checkable and exact:

- **Screen texts** quoted exactly: `The user lands on the sign-in page with «You have been signed out.» and the session is ended`.
- **API refusals** with the code and message as the backend returns them: `401 Unauthorized — Authentication credentials were not provided.` (A CSV field can hold no comma or double quote: write the message without quotes.)
- **Logs** with the field values from the developer's comment: `A log entry with event session_entered; ends_at after 30 min`.
- **Negatives stated plainly:** `is NOT displayed`, `Nothing is logged`, `Other browsers' sessions are not affected`.
- **Timing words** where they matter: `on its next action`, `after 30 min`.

## Where QA's checks come from

Besides the story: **developer comments** on the ticket (event names and fields, new tables, scope changes) become cases quickly. Read every comment and turn each described behaviour into a step.

## Preconditions

Account type, data and state needed before step 1; no real emails or IDs.

## Roles

Start from the roles in the story ("As a…", business rules, who sees what). For each role in scope: one case. For each role the story excludes: a negative step in the nearest case, or its own case if there are several checks. Use the profile's roles, plus the account variants the team tests:

- active account; account not enabled for the feature; account with an unpaid or inactive subscription
- admin; employee with the permission; employee without it
- an individual user
- platform admin; support or operations user
- an older implementation of the same screen, when the story touches it ("not affected")

Only list a variant when the story or its comments make it relevant.

## Coverage checklist

Walk every line. Each is covered by a case, or marked `N/A (<reason>)` in the preview. Never skip silently.

| Dimension | Typical check |
|---|---|
| Happy path | The story's "I want…" works and shows the "so that…" |
| Negative / unhappy | Invalid input, rejected action, missing permission |
| Boundary values | Min and max, limits, counts, dates at the edge |
| Input validation | Required fields, formats, file type and size |
| Roles and permissions | Each role in scope; each excluded role refused |
| Security | Hidden control forced from the browser; direct URL without the role; the check is server-side on every load |
| Session and sign-in | Expired session, signed out in another tab, idle timeout |
| State transitions | Each status change; actions refused in the wrong status |
| API behaviour | Response codes and error codes for refusals |
| Data integrity | Values saved and shown back the same; history rows kept |
| Audit / logs | Events written |
| Notifications | Who is told, by which channel, with which text |
| Background jobs / timers | Deadlines, sweeps, reminders |
| Integrations | Each external service, including its failure |
| Empty states | No data yet; the empty message text |
| Lists | Search, filter, sort, paging, large lists |
| Concurrency | Two users or two tabs acting on the same item |
| UX behaviour | What the user is told next, disabled controls, loading |
| Regression | Nearby screens and older implementations not affected |

## Priority from risk

| Risk | Priority | Typical cases |
|---|---|---|
| Critical | Highest | Money, signing, legal effect, security, data loss |
| High | High | The main flow of the story, permissions |
| Medium | Medium | Validation, empty states, notifications |
| Low | Low | Cosmetic, wording, layout |

## Convert mode

Keep the existing cases' meaning and wording; change only the shape. Split a step that holds two actions only when it has two expected results. List anything that could not be converted (a step with no expected result, a screenshot-only check) instead of filling it in.
