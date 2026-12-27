# Optimize

Find the most direct way code can do its job, prove it with a measurement, and make the change.

## What it includes

- `optimize`: reads the code as if for the first time and asks of each piece of work whether it needs to happen, happen again, do this much, happen now, happen one at a time, or cost this much. It measures before and after, keeps a change only when the number moved, and reports what it kept, what it undid and what it could not measure.

## When to use it

Use it on a folder, a file or a finished change, when the code works and you want it to do less. Type `/optimize`, then name the target. With nothing named, it takes your change against the base branch, default `main`.

It removes code first and speeds code up second. It may change how the inside of the code behaves. It does not change what users or other programs depend on: it reports that change and what it would gain, and leaves the decision to you.

## What it needs

Nothing beyond the agent. A benchmark in the repository helps; without one it counts calls, allocations or time itself.

Three things differ per repository: what must not change, how to measure, and the checks to run. Put them in your `AGENTS.md` under an `Optimize` heading:

```md
### Optimize

- **Contracts:** the public API, the CLI's output and the config file's format.
- **Benchmarks:** `go test ./internal/search -run '^$' -bench . -benchmem`.
- **Checks:** `./x check`.
```

Its order of questions and its rules for measuring draw on the performance playbook and benchmark checklist in [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, the algorithm principle in [dyl-stack](https://github.com/cursor/plugins/tree/main/dyl-stack) by Dylan Gattey, and the code quality review in [cursor-team-kit](https://github.com/cursor/plugins/tree/main/cursor-team-kit) by Cursor, all MIT licensed. The text here is Aro's own.

## Install

In Claude Code:

```
/plugin marketplace add arocomputer/plugins
/plugin install optimize@aro
```

In Codex:

```
codex plugin marketplace add arocomputer/plugins
codex plugin add optimize@aro
```

For OpenCode, Pi and Cursor, or to pin one version for a whole repository, copy `skills/optimize/` into your repository's `.agents/skills/`. The [`skills` action](https://github.com/arocomputer/actions/tree/main/skills) keeps that copy in step with this repository.

## License

[MIT](LICENSE)
