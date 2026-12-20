# Decomment

Cut needless comments from a diff with a fresh read-only reviewer, fix what they were hiding, and turn claimed constraints into code, tests or lint.

## What it includes

- `decomment`: starts a read-only reviewer that has never seen the code, gives it a short list of comments worth keeping, and acts on its report. It deletes the rest, fixes the workarounds those comments excused, and offers a type, a check, a test or a lint rule for each `do not remove`.

## When to use it

Use it before review, or when asked to clean up comments. Type `/decomment`. With nothing named, it takes your diff against `main`.

## What it needs

The reviewer runs through [Ask](https://aro.computer/ask). Without Ask, the agent rereads the files itself.

Two things differ per repository: what it can't change, and the checks to run. Put them in your `AGENTS.md` under a `Decomment` heading:

```md
### Decomment

- **What we can't change:** Node.js, Bun, provider protocols and OAuth.
- **Checks:** `bun run check` and `bun run test`.
```

## Install

In Claude Code:

```
/plugin marketplace add arocomputer/plugins
/plugin install decomment@aro
```

In Codex:

```
codex plugin marketplace add arocomputer/plugins
codex plugin add decomment@aro
```

For OpenCode, Pi and Cursor, or to pin one version for a whole repository, copy `skills/decomment/` into your repository's `.agents/skills/`. The [`skills` action](https://github.com/arocomputer/actions/tree/main/skills) keeps that copy in step with this repository.

## License

[MIT](LICENSE)
