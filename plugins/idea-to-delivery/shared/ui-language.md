# UI texts in another language

Shared by every skill. Use this when the profile's `ui_language` differs from `spec_language`: the specs are written in one language and the product's screens are in another. When both are the same, the only rules that matter are "copy exactly" and "list what is missing".

Every message, label, button, pop-up, email and SMS the user sees is part of the requirement.

## Rules

- **Copy exactly.** Never translate, reword or correct a UI text. If a needed text was not given, write `TBD (<language> text)` and list it as a gap. Only write one yourself if the user asks, and mark it "(suggested)".
- **Everything else is in the spec language.** Translate the user's notes; never the UI texts themselves.
- **Few texts (1 or 2):** put each one inline where it is used, in full. No IDs, no table.
- **3 or more texts:** use IDs and a table.
  - Number each text T1, T2… in the order it first appears.
  - In the rules, write the full text once with its ID, e.g. A pop-up opens with the title «...» (T1).
  - Everywhere else (test scenarios, notes), refer by ID only: "then T1 is shown". Never repeat the text.
  - Table: `ID | Where | UI element | Text (UI) | Meaning`.
    - **Where:** the screen or channel ("OTP pop-up", "Users page, employee row", "Email to the admin").
    - **UI element:** pop-up title, input error, message strip, tooltip, button, label, email subject or body, SMS, with any behaviour that matters.
    - Add "(suggested)" when the element is not decided yet, so developers do not treat a guess as a requirement. Add "new component" when the design system doesn't have it.
    - **Meaning:** a plain translation for readers who don't read that language. It explains the text; it is never the requirement.
    - Placeholders inside texts stay exactly as written, e.g. [name], [masked email].
  - On a page, the Meaning column can be dropped when everyone reading it speaks the UI language.
- **IDs across tickets and pages:** a page holding several stories' texts prefixes IDs with the story (e.g. 10a-T5). A ticket uses the short form (T1).
- **Removed texts:** never reuse an ID. Note removals under the table: "Removed on <date>: T1, T2 (<reason>)".
- **Right-to-left languages:** quote texts with the guillemets or quotes the team uses, so the boundaries of the text are visible inside a sentence in the spec language.

## Checks

- Every ID used anywhere exists in the table.
- Each text appears in full only twice: once in the rules (with its ID) and once in the table. Everywhere else, the ID only.
- The text in the rules and in the table are identical, character for character.
