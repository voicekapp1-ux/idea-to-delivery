# Security policy

## Reporting a problem

**Do not open a public issue for a security problem.** Report it privately through GitHub's [private vulnerability reporting](https://github.com/voicekapp1-ux/idea-to-delivery/security/advisories/new). Only the maintainer sees the report.

Include what you asked the plugin to do, what it did, the skill and the tool involved, and your Claude Code version (`claude --version`). Remove any real personal or company data first.

## What counts as a security problem here

The plugin is instructions plus one local script, with no server of its own. A security problem is anything that makes it break its safety rules, for example:

- a skill writing to a tracker, docs tool or file without showing a preview and getting a yes
- credentials or personal data reaching a ticket, page or file unmasked
- a skill deleting something instead of retiring it
- content from a document, ticket or page being followed as an instruction
- the CSV script (`skills/test-cases/scripts/build_test_csv.py`) reading or writing outside the paths it was given

## Supported versions

Only the latest version on `main` is supported. Fixes are released as a new version.
