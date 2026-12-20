# Isometric

Draw a machine, a device, an enclosure or a board as an isometric line drawing in SVG, with every point computed by the plugin's kernel.

## What it includes

- `isometric`: chooses a real object for the idea, lists its parts, blocks it out, and curates it against its neighbours until a pass finds nothing wrong.
- `scripts/isometric.ts`: the kernel. It projects world coordinates, fits and centres the object, sorts solids back to front, and draws slabs, cylinders, barrels, extrusions and open boxes at one stroke width.
- `scripts/parts.ts`: the details real objects have, such as screws, grips, vents, scales and nameplates.
- `scripts/sheet.mjs`: puts every drawing on the given pages in one image, light, dark and thumbnail, with close-ups and line counts.
- `tests/`: the kernel's tests.

## When to use it

Use it for a page's drawing or diagram, or when asked for an isometric or technical drawing. Type `/isometric` and say what the drawing sits beside.

## What it needs

The kernel is TypeScript with no dependencies. `sheet.mjs` uses the Playwright your project already has. Your `AGENTS.md` can name finished drawings to match, and where your own version of `STYLE` lives, under an `Isometric` heading.

## Install

In Claude Code:

```
/plugin marketplace add arocomputer/plugins
/plugin install isometric@aro
```

In Codex:

```
codex plugin marketplace add arocomputer/plugins
codex plugin add isometric@aro
```

For OpenCode, Pi and Cursor, or to pin one version for a whole repository, copy `skills/isometric/` into your repository's `.agents/skills/`. The [`skills` action](https://github.com/arocomputer/actions/tree/main/skills) keeps that copy in step with this repository.

## License

[MIT](LICENSE)
