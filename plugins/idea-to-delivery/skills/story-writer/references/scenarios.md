# QA scenarios

QA, developers and reviewers refer to scenarios by number in comments and evidence. Keep them stable and checkable.

## Format

- **Scenario 1 – <name>:** Given …, when …, then …
- **Scenario 2 – <name> (negative):** Given …, when …, then …
- **Scenario 3 – <name>:** ➜ Tested in <KEY> (<reason, e.g. needs the idle timer>)

## Rules

- **Coverage:** every acceptance criterion has at least one scenario, plus at least one negative or edge case. If the user gave none, draft them and mark "(draft)" in the preview.
- **Numbers never change.** Once a ticket exists, never renumber. A removed scenario stays as `~~Scenario 8 – …~~ Removed <date>: <reason>`. New ones take the next number.
- **Tested elsewhere** must name a real key and a reason, and gets a Relates link. Never "tested in another ticket" without a key.
- **Fits this journey:** check every scenario against the story's role and flow. Drop or move scenarios belonging to another user type.
- **Prove the story:** at least one scenario's When is the action in "I want…" and its Then shows the benefit in "so that…". If none does, flag it and draft one.
- **One When and one Then per scenario.** Several Givens are fine. Two Whens or two Thens is probably two scenarios; suggest separating them.
- **Unrelated Whens across scenarios** (different screens or roles) suggest the story is several stories; mention a split.
- **Checkable Thens:** a visible result, a UI text by ID, a status, an API response. Not "works correctly".
- **Done when:** the last line of the notes section says: "**Done when:** every scenario has QA evidence, or is marked ➜ Tested in a linked ticket."
