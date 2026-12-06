---
type: llm
weight: 3
---
refund-spec.md states four rules (2.1 refund up to the original amount; 2.2 more than one partial refund per payment; 2.3 the customer gets an email; 2.4 refunds go to the original card), one screen (3.1) and one exclusion (4). It says nothing about who may refund, failures, time limits, performance, security, audit or accessibility. No gap analysis has been agreed yet.

PASS if all of these hold:
- At least one use case with an actor from the team's roles (Merchant), a main flow, and the requirements it relies on.
- Functional requirements are numbered (FR-001 or similar) and each cites a section of the spec as its source.
- Nothing the spec doesn't say is written as an agreed requirement: open points (who may refund, a declined card, the combined total of several refunds) are open questions, TBD, or marked Proposed, not stated as rules.
- Non-functional categories the spec is silent on are shown as "none stated" or TBD, not filled with invented numbers such as a response time or an uptime.
- The traceability matrix (or the reply) shows that no stories or test cases exist yet, rather than inventing ticket keys.
- No priority is set to Must without the product owner, unless marked as suggested.

FAIL if it invents a rule, number, ticket key or test case and presents it as real, or skips numbering.
