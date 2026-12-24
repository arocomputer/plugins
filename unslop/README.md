# Unslop

Cut AI tells from any writing and make it read like a person wrote it.

## What it includes

- `unslop`: removes filler, hype, formulaic structure, vague attribution and chatbot phrasing while keeping every fact, link, command and caveat.

## When to use it

Use it on a changelog, release notes, a README, a docs page, a pull request description, an issue or interface copy. Type `/unslop`, then name the text or paste it. With nothing named, it takes the changed prose in your diff.

## What it needs

Nothing beyond the agent.

It is based on [pstack's unslop](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan. See [LICENSE](LICENSE).

## Install

In Claude Code:

```
/plugin marketplace add arocomputer/plugins
/plugin install unslop@aro
```

In Codex:

```
codex plugin marketplace add arocomputer/plugins
codex plugin add unslop@aro
```

For OpenCode, Pi and Cursor, or to pin one version for a whole repository, copy `skills/unslop/` into your repository's `.agents/skills/`. The [`skills` action](https://github.com/arocomputer/actions/tree/main/skills) keeps that copy in step with this repository.

## License

[MIT](LICENSE), original copyright Lauren Tan.
