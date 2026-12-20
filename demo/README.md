# Demo

Show how a change will look and feel as a small demo you can run, with made-up content, before anyone builds it.

## What it includes

- `demo`: picks what needs judging, builds it with made-up content, checks it at several sizes, and gives you the command that opens it. The real code isn't touched.
- `scripts/stage.py`: plays a terminal demo. It redraws at once on a resize, plays again or pauses on a key, and puts the terminal back when you quit. It can also print the demo as plain text at any width.
- `tests/`: the script's tests.

## When to use it

Use it when words or a screenshot can't settle how something should look or move: a new screen, a loading state, a command's output. Type `/demo` and say what you want to see.

## What it needs

A terminal demo needs Python 3.9 or newer on macOS or Linux, and nothing else. A page demo is one HTML file.

## Install

In Claude Code:

```
/plugin marketplace add arocomputer/plugins
/plugin install demo@aro
```

In Codex:

```
codex plugin marketplace add arocomputer/plugins
codex plugin add demo@aro
```

For OpenCode, Pi and Cursor, or to pin one version for a whole repository, copy `skills/demo/` into your repository's `.agents/skills/`. The [`skills` action](https://github.com/arocomputer/actions/tree/main/skills) keeps that copy in step with this repository.

## License

[MIT](LICENSE)
