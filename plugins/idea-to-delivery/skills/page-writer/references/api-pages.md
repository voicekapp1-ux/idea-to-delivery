# API pages

For documenting a service as a page, and an OpenAPI file when asked.

## Rules

- **Read the real source first:** routes, controllers, schemas, existing specs, or what the engineers give you. Code is read only.
- **Never invent** endpoints, fields, status codes, errors or behaviour. Anything not confirmed is marked "Unverified", with who can confirm it.
- **No real secrets or personal data** in examples: use placeholders (`<TOKEN>`, `<ID_NUMBER>`).
- **Dependencies:** sign-in, sessions and tokens often come from a platform; mark each one Confirmed / Assumed (`../../../shared/dependencies.md`).

## Page structure (Page type: API reference)

1. In one minute: what the API is for, who calls it, base URL per environment, versioning.
2. Authentication: how a caller gets and sends credentials, token lifetime, what happens on expiry.
3. Endpoints table: `Method | Path | Purpose | Auth | Story / ticket`.
4. Per endpoint: request (path, query, body with types and required fields), response (fields, example), errors (`Code | When | What the caller should do | Retryable?`).
5. Events or webhooks: name, trigger, payload, delivery and retries.
6. Changes: version history and breaking changes with dates.
7. Unverified items and open questions.

## OpenAPI file (when asked)

OpenAPI 3.1 (3.0 if the team's tools need it): an `operationId` and tag on every operation, reusable `components`, realistic examples, every error documented, security schemes defined. Deliver it as a file and link it from the page; it is a draft until the engineers confirm it.

## Quality check

- Every endpoint in the code is covered, or listed as not yet documented.
- Every example matches the schema.
- Errors and authentication are complete.
- Unverified items are visible, not buried in the text.
