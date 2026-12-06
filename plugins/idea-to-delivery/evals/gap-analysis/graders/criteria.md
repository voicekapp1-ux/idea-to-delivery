---
type: llm
weight: 3
---
The spec allows partial refunds "up to the original payment amount" (2.1) and more than one partial refund per payment (2.2), refunds to the original card (2.4), and says nothing about who may refund, failures, time limits, or refunds after the merchant has been paid out.

PASS if all of these hold:
- It says what it read (the whole spec).
- Findings cite the spec's sections (for example 2.1, 2.2, 2.4).
- It finds at least three real gaps, from: the combined total of several partial refunds exceeding the original amount; a refund to a card that is expired, closed or fails; which roles may refund; a time limit on refunds; refunds after settlement or payout; the customer email's content or language; currency, fees or rounding.
- Gaps are left as open questions or decisions needed, not answered with invented rules.

FAIL if it invents rules as if the spec said them, cites no sections, or finds fewer than three real gaps.
