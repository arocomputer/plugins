# Working on Aro's plugins

This repository is a catalog of plugins for coding agents. Each plugin is a
folder at the root that someone installs on its own. `CLAUDE.md` is a symlink to
this file. The [README](README.md) lists the plugins and how to install one.

## Commands

| Command | What it checks |
| --- | --- |
| `./x plugins` | Every manifest, catalog entry, skill's front matter and relative link |
| `./x test` | The checker's tests and each skill's own tests |
| `./x check` | Both. Run it before review |

## What a plugin holds

| File | For |
| --- | --- |
| `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json` | The manifests. Same name, version and description in both |
| `README.md` | What it includes, when to use it, what it needs, how to install it |
| `CHANGELOG.md` | What changed, for someone using it |
| `LICENSE` | MIT, in every plugin |
| `skills/<skill>/SKILL.md` | The skill. Scripts and tests sit beside it |
| `skills/<skill>/agents/openai.yaml` | Stops Codex running the skill on its own |

Both catalogs, `.claude-plugin/marketplace.json` and
`.cursor-plugin/marketplace.json`, list every plugin with the description its
manifests give.

## Working rules

- One plugin does one job. Make a new plugin before you grow one.
- A skill names no tool that only one agent has, so one folder serves all of
  them. It holds nothing about one repository either: what differs per
  repository goes in that repository's `AGENTS.md`, under a heading the skill
  names.
- Write a skill the way `writing/` reads: the job first, the usual failure,
  the steps, then what to reply. Keep only lines that change a decision.
- Don't copy another author's skill in without its license and credit. Prefer depending on
  it and saying so in the README; an adapted plugin keeps the original author's LICENSE
  and credit, as `unslop` does with pstack's skill.
- Record what changed under `## Unreleased` in the plugin's changelog.
- Use a `<type>/<slug>` branch, sign off commits and ship through a pull
  request. Leave merging to the owner.
- Pin Actions by full commit SHA.

## Releases

A plugin's version is the newest `## vX.Y.Z` in its changelog, and `0.0.0`
before its first. To release, rename `## Unreleased` to the version and set it
in both manifests. Merging that pull request tags `<plugin>/vX.Y.Z`. The owner
chooses the number. A release tag can't be moved or deleted.
