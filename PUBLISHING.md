# Before you push

This folder is a ready-to-push GitHub repository: a marketplace at the root, the plugin in `plugins/idea-to-delivery/`. A few things only you can decide. Delete this file once they're done.

## 1. Decide

- [x] **GitHub name:** `voicekapp1-ux`, filled in everywhere. The repository is assumed to be called `idea-to-delivery`; if you name it differently, run `git grep voicekapp1-ux/idea-to-delivery` and change those lines.
- [ ] **Who holds the copyright.** `NOTICE`, `author` in `plugins/idea-to-delivery/.claude-plugin/plugin.json` and `owner` in `.claude-plugin/marketplace.json` all say `voicekapp1-ux`. Change all three if it should be your full name or your company.
- [ ] **The QA credit.** `NOTICE`, the plugin README and the test-cases skill credit @ahmedaltawaam for the test-case approach. Check they're happy for it to be published publicly under Apache-2.0, since the original permission was for private use.
- [ ] **Nothing private left in.** The examples and samples use an invented company (Acme) and invented people. Have a last look for anything from your own clients.

## 2. Push

Create an empty **public** repository called `idea-to-delivery` under `voicekapp1-ux` on GitHub (no README, no licence: they're already here). The remote is already set, so from this folder:

```
git push -u origin main
```

## 3. Check it installs

```
claude plugin validate .
```

Then, in a new Claude Code session in an empty folder:

```
/plugin install idea-to-delivery --marketplace voicekapp1-ux/idea-to-delivery
```

and say "set up Idea to Delivery".

## 4. Before calling it a release

- [ ] Run the evals once (`plugins/idea-to-delivery/evals/README.md`). They have never been run.
- [ ] Tag it: `git tag v0.2.0 && git push --tags`
- [ ] Optional: to list it in the public plugin directory, run `claude plugin validate . --profile directory` first.
