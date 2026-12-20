# Writings

Write or rewrite prose the way a person would say it to the reader, and cut what the reader doesn't need.

## What it includes

- `writings`: finds the news, sizes the moment, writes it in a human voice, then cuts every sentence that repeats, explains how the thing was built, or gives the reader nothing to use. It says how much voice each kind of text gets, from a release title down to reference, which gets none.

## When to use it

Use it on a changelog, release notes, a README, a docs page or a pull request description. Type `/writings`, then name the files or paste the text. With nothing named, it takes the prose in your diff.

## What it needs

`writings` finishes by running `unslop`, which cuts AI tells. That skill is Lauren Tan's, from [pstack](https://github.com/cursor/plugins/tree/main/pstack). Install pstack too, or keep a copy of its `unslop` skill in your repository.

## Install

In Claude Code:

```
/plugin marketplace add arocomputer/plugins
/plugin install writings@aro
```

In Codex:

```
codex plugin marketplace add arocomputer/plugins
codex plugin add writings@aro
```

For OpenCode, Pi and Cursor, or to pin one version for a whole repository, copy `skills/writings/` into your repository's `.agents/skills/`. The [`skills` action](https://github.com/arocomputer/actions/tree/main/skills) keeps that copy in step with this repository.

## License

[MIT](LICENSE)
