# Try it in two minutes

Sample inputs for an invented team, so you can see what the toolkit does before setting it up for your own. Nothing needs to be connected.

## Start

1. Make an empty folder and copy the five input files into it: `team-profile.md`, `refinement-notes.md`, `refund-spec.md`, `backlog.csv` and `sprint-35.csv`. Leave `finished/` out: it holds finished work, and you want to see the toolkit produce its own.
2. Open Claude Code in that folder.
3. Paste one of the requests below.

`team-profile.md` is a finished profile for the invented team. Every job uses the export fallback, so nothing leaves your folder, and nothing is written even there until you say yes.

## Requests to paste

| Paste this | What to look for |
|---|---|
| Draft a ticket from refinement-notes.md | The full preview before anything is created. The failed-attempt limit stays `TBD` because nobody knew it; "quickly" is flagged; the customer's name, phone and email are masked |
| Run a gap analysis on refund-spec.md | What was read, findings cited by section, and the gaps the spec leaves open (several partial refunds adding up to more than the payment; a card that has expired), asked as questions rather than answered |
| What are we assuming with partial refunds? | Assumptions ranked by risk, with the cheapest check for the riskiest few |
| Write the requirements spec for partial refunds | Use cases and numbered requirements, only from what the spec actually says, with the open points kept apart |
| Summarise refinement-notes.md and list the actions | Sam's action kept with no invented date, the attempt limit left TBD, the customer masked, and the "3 points" kept as one developer's view |
| How did Sprint 35 go? (sprint-35.csv) | The retired ticket, the merged-but-untested one and the sub-task's point are not counted as done; the bug added mid-sprint is shown as scope change |
| Write the release notes for Sprint 35 | Only the three shipped tickets go in; the others are listed apart with their reason; the release date is asked for, not guessed |
| Groom the backlog in backlog.csv | The duplicate, the 13-point story, the stale tickets and the vague one, all found; changes proposed, nothing changed, nothing deleted |
| Draw the refund flow as a diagram | A Mermaid flow in the team's roles |

Then try saying no, or asking for a change, at a preview: nothing is written until you give a plain yes.

## What's in the files

| File | What it is | What's planted in it |
|---|---|---|
| `team-profile.md` | The invented team's settings | Nothing; it's a working profile |
| `refinement-notes.md` | Notes from a refinement call | A missing number, a vague word, a customer's personal data |
| `refund-spec.md` | A short spec | Rules that conflict once combined, and cases nobody decided |
| `backlog.csv` | Seven backlog tickets | A duplicate, an oversized story, stale items, a vague story, a dependency |
| `sprint-35.csv` | One sprint's issues | A retired ticket, a merged-but-untested one, points on a sub-task, a bug added mid-sprint |
| `finished/story-ACM-412.md` | A finished ticket for the same team | What good looks like: the template filled in, criteria testable, sources cited |
| `finished/test-cases-ACM-412.md` | Its base test cases | One case per role, every step with its own expected result |

The eval suite (`../evals/`) uses these same files as its inputs. Change a planted problem here and the eval that checks for it needs the same change.

When you're ready for your own team, say **"set up Idea to Delivery"** in your own project folder.
