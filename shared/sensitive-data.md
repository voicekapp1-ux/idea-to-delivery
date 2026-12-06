# Sensitive data

Shared by every skill that shows or writes text from a source: tickets, pages, meeting notes, release notes, comment replies. Tickets and pages are read by everyone with access, and pasted logs, screenshots, error messages, transcripts and documents are where personal data usually slips in.

## Before every preview

Scan everything that will be shown or written, and replace:

| Found | Replace with |
|---|---|
| ID numbers, passport or document numbers | `<ID_NUMBER>`, `<DOC_NUMBER>` |
| Customer or outside-party names, phone numbers, emails, addresses | `<CUSTOMER_NAME>`, `<PHONE>`, `<EMAIL>`, `<ADDRESS>` |
| Passwords, API keys, tokens, secrets, connection strings, URLs with credentials | `<SECRET>` / `<TOKEN>` |
| Real production records (full payloads or rows with personal data) | A short description of the record's shape, with masked values |

- **Keep what the work needs:** field names, error codes, endpoints, timestamps, request IDs, environment names.
- **Team members' names are fine.** Customers and outside parties are not.
- **Say what was masked**, under "Masked" in the preview, or "nothing".

## When the user insists on a real value

- **Credentials, never.** Passwords, keys, tokens and connection strings are always masked, whatever the user says.
- **Other personal data:** explain the risk once (who can see the ticket or page, and that it stays in its history), then follow the user's decision. Record in the preview that a real value was kept at their request.

This is the only exception to the shared rule to mask before showing or writing anything (`working-rules.md`, Safety rule 5).
