# Dependencies on a platform or another team

Shared by every skill. Most rework comes from assuming how something outside the team behaves. Confirm before assuming.

Fill `platform` in the profile when the product sits on a shared platform (a core system, another team's service, a government or partner integration). If it doesn't, this file still applies to any third-party service.

## Spot them

A requirement depends on something outside the team when it relies on:

- sign-in, single sign-on, sessions, tokens, idle timeout
- accounts and their status (active, blocked, subscription)
- one-time codes, SMS or email sending, notifications
- roles and permissions
- payments
- pages, menus or navigation owned by another team
- audit logs
- any external service: identity, registry, tax, payment, document signing

It depends on a **service not integrated yet** when the requirement assumes two systems already talk to each other and nobody has built that.

## Record them

List each dependency and mark it:

- **Confirmed**: a source says it works this way (link, ticket key or person)
- **Assumed**: not confirmed. Write it as an assumption, never as a rule
- **Not integrated yet**: the connection does not exist. Treat it like an assumption, and say what the team would need

Example:

> **Depends on the platform:**
> - Session length: Assumed, 30 min (DEC-015), not confirmed with the platform team
> - SMS sending: Confirmed (ACM-412)

## Act on them

- Show the count of assumptions as a gap, and suggest confirming them with the owner named in the profile's `escalate` before sprint planning.
- Never message or tag that person yourself. Offer to draft a short question for the user to send.
- If the dependency later turns out different, the requirement needs an update (story-writer's update flow).
