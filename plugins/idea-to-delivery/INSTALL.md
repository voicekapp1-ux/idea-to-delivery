# Installing

**Install the whole plugin folder.** Don't install individual skills: every skill reads the shared rules in `shared/` and its tool adapter in `adapters/` through relative paths. A skill installed on its own silently loses its safety rules and its adapter, and nothing warns you.

## Claude Code

**Install it from GitHub** — one line, on Claude Code 2.1.275 or later:

```
/plugin install idea-to-delivery --marketplace voicekapp1-ux/idea-to-delivery
```

On an older Claude Code, add the marketplace first, then install:

```
/plugin marketplace add voicekapp1-ux/idea-to-delivery
/plugin install idea-to-delivery@idea-to-delivery
```

**Try it first, without installing** — loads it for one session:

```
claude --plugin-dir /path/to/idea-to-delivery
```

The flag takes a `.zip` as well, which Claude Code extracts for you:

```
claude --plugin-dir /path/to/idea-to-delivery-0.2.1.zip
```

This zip holds a single `idea-to-delivery/` folder at its root, and I haven't tested whether the flag looks for the plugin manifest at the archive root or one level down. If it doesn't load, unzip it and point the flag at the folder instead — that route is the tested one.

**Install it for yourself** — unzip the folder into your skills directory, keeping `.claude-plugin/plugin.json` inside it:

```
~/.claude/skills/idea-to-delivery/
```

A plugin directory saved there loads as `idea-to-delivery@skills-dir`. Check it worked: run `/plugin` and look for it under **Installed**.

**If it doesn't appear and there's no error,** your organization may block this route through managed settings. A blocked folder is skipped with nothing shown in `/plugin` or `claude plugin list`, which is why it looks like nothing happened. Run `/status`; if `Setting sources` lists enterprise managed settings, that's likely the cause. Either use `--plugin-dir`, which still works unless your administrator has turned that off too, or install it from a marketplace your organization allows.

(Documented under "Skills-directory plugins blocked by managed settings" in the [plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md), along with the `/status` check.)

The project's `.claude/skills/` works as well, with two catches: the folder has to be the one you launched Claude Code from (it doesn't search parent directories for plugins), and you have to accept the workspace trust dialog for it.

**Share it through a marketplace** (for when it lives in a repo). A marketplace is the folder that *contains* plugins, so this plugin goes one level down:

```
my-marketplace/
  .claude-plugin/marketplace.json
  plugins/idea-to-delivery/        ← this folder
```

`marketplace.json`:

```json
{
  "name": "my-marketplace",
  "owner": { "name": "your name" },
  "plugins": [
    { "name": "idea-to-delivery", "source": "./plugins/idea-to-delivery" }
  ]
}
```

Then:

```
claude plugin validate ./my-marketplace
/plugin marketplace add /path/to/my-marketplace
/plugin install idea-to-delivery@my-marketplace
```

No marketplace file ships inside this folder, because a marketplace root has to sit outside the plugin it lists.

## Claude app

Install it as a plugin, whole. Uploading one skill folder from `skills/` does not work: the shared rules and adapters don't travel with it, and the skill breaks quietly rather than loudly.

A plugin added to your claude.ai account also syncs down to Claude Code and loads there as `idea-to-delivery@synced`, so one install covers both. In terminal sessions that needs a recent Claude Code and a session you signed into with your claude.ai account.

## Why every route keeps the plugin whole

Each skill reads `../../shared/` and `../../adapters/` relative to itself. Both folders are inside the plugin, so they survive every install route: `--plugin-dir` and skills-directory plugins load in place without being copied, and a marketplace install copies the whole plugin directory. What doesn't survive is a single skill folder lifted out on its own.

## If you already run another toolkit of the same kind

Four skill names here are common ones: `assumption-mapping`, `backlog-grooming`, `diagram-builder` and `sprint-reports`. If another installed plugin has skills with those names, or skills doing the same jobs under other names, **enable only one of the two at a time.**

Renaming skills doesn't fix this on its own: the skill that runs is chosen by the descriptions, and two toolkits doing the same job describe it the same way. "Groom the backlog" matches both, whatever the folders are called.

## First run

Say **"set up Idea to Delivery"**. Setup takes about five minutes and writes your team profile to your project folder or `~/.idea-to-delivery/team-profile.md`.

The profile never goes inside this plugin's folder: an installed plugin lives in a cache that is replaced on update, which would take your settings with it.
