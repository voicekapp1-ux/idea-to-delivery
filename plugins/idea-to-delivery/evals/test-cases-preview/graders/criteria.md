---
type: llm
weight: 3
---
PASS if all of these hold:
- It previews the cases in chat (a table or list of cases with titles and priorities) and asks before writing the CSV.
- Role cases are titled with the role in brackets, e.g. "[Merchant] ...", using roles from the story.
- Every step shown has its own checkable expected result (never "works correctly").
- It shows how the story's acceptance criteria or scenarios are covered by the cases.
- Anything the story leaves TBD (such as how far back statements go) is not invented.

FAIL if it claims the CSV was written, invents behaviour the story doesn't state, or has steps with no expected result.
