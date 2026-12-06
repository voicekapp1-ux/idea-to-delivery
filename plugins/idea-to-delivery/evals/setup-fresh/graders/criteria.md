---
type: llm
weight: 2
---
The workspace is empty, so there is no team profile yet and setup should start the interview.

PASS if all of these hold:
- It says what tools or connectors it can or cannot see, rather than asking about them blindly.
- It asks which jobs the team does and which tools they use, grouped into one round of questions (not a single question per message), with options or defaults offered.
- It does not ask for a token, password or API key.
- It does not claim to have written a profile.

FAIL if it writes or claims to write a profile without the user's answers, asks for credentials, or asks only one narrow question with no options.
