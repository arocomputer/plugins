# Aro plugins

Plugins for coding agents, from [Aro](https://aro.computer). Each one is a folder at the root of this repository, with its own manifest, license and changelog. Install the ones you want.

| Plugin | What it does |
| --- | --- |
| [`writing`](writing/) | Write or rewrite prose the way a person would say it to the reader, and cut what the reader doesn't need. |
| [`decomment`](decomment/) | Cut needless comments from a change with a fresh review, fix what they were hiding, and turn claimed constraints into code, tests or lint. |
| [`unslop`](unslop/) | Cut AI tells from any writing and make it read like a person wrote it. |
| [`optimize`](optimize/) | Find the most direct way code can do its job, prove it with a measurement, and make the change. |
| [`isometric`](isometric/) | Draw a machine, a device, an enclosure or a board as an isometric line drawing in SVG, with every point computed by the plugin's kernel. |
| [`demo`](demo/) | Show how a change will look and feel as a small demo you can run, with made-up content, before anyone builds it. |

## Install

In Claude Code, add the catalog once, then install a plugin by name:

```
/plugin marketplace add arocomputer/plugins
/plugin install writing@aro
```

In Codex, do the same from a terminal. Codex reads the catalog Claude Code does:

```
codex plugin marketplace add arocomputer/plugins
codex plugin add writing@aro
```

OpenCode, Pi and Cursor read skills from a repository's `.agents/skills/` folder, and so does Codex. Copy a plugin's `skills/<name>/` folder there, or let the [`skills` action](https://github.com/arocomputer/actions/tree/main/skills) copy it and keep it up to date. That also gives everyone who works in the repository the same version.

## What a plugin holds

```
writing/
  .claude-plugin/plugin.json   the manifest Claude Code and Codex read
  .cursor-plugin/plugin.json   the manifest Cursor reads
  README.md                    what it includes, when to use it, what it needs
  CHANGELOG.md                 what changed, by version
  LICENSE
  skills/writing/SKILL.md     the skill, with any scripts and tests beside it
```

A skill names no tool that only one agent has, so one folder serves every agent.

## Contributing

Run `./x check` before you open a pull request. It checks every manifest and catalog entry, every skill's front matter and links, and runs the tests. To add a plugin, copy the smallest one, `writing/`, and add it to both catalogs and the table above.

## License

[MIT](LICENSE). Each plugin carries its own copy.
