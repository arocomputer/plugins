---
name: demo
description: Build a small demo someone can run to see how a change will look and feel, with made-up content, before the real thing is built. Use for /demo, or when asked to show, mock up or preview a design.
disable-model-invocation: true
---

# Demo

Show the change before you build it. The reader runs one command, watches it, and says yes or says what's wrong.

The usual failure is a demo that flatters the idea: short names, no errors, nothing slow, one window size. It gets a yes, and the real thing gets a no. Another is a demo that turns into the real thing, with a server to start and code to review before anyone can look.

## Scope

Use the design you were given, or the one just proposed in the conversation. Pick the one thing that has to be judged, and leave out what everyone already agrees on. With several designs to compare, show them one after another in the same demo, each with its name above it.

If a still picture in your reply would settle it, send that and stop. A demo earns its cost when something moves, waits, streams or changes size.

## 1. Read the real thing

Open the code or the screen the change belongs to. Take its colours, words, spacing, keys and symbols from there, never from memory. If the change copies another program, read that program's code too.

Then check that the real thing could do what you're about to show. Find where each piece of information comes from. If the design needs something the program doesn't have, such as a progress number nobody sends, change the design now or tell the reader in your reply.

## 2. Write the story

List the moments the demo plays, in order. Use content that looks like the reader's own work, and cover:

- the ordinary case, at the speed it really runs
- something slow, long enough to see what waiting looks like
- something that fails
- something too long to fit
- the end, with everything finished on screen

Aim for 15 to 30 seconds. Skip a moment that can't happen here.

## 3. Build it

- **Outside the project.** Use a temporary folder. Change no project files and add no dependencies.
- **One file, one command.** No build step, no server and no setup.
- **Nothing real.** It reads no accounts, runs no commands, opens no connections and touches no program the reader has open. Every result is typed in by you.
- **Says so.** The first line reads that it's a demo and nothing in it is real.
- **Matches what it stands for.** A terminal program gets a terminal demo. A page gets one HTML file with its styles and scripts inside.

It is thrown away afterwards, so write it plainly and don't polish the code.

### In a terminal

Copy [scripts/stage.py](scripts/stage.py) beside your demo. It handles drawing, resizing, keys and putting the terminal back. You write what appears and when. A row is a list of `(style, text)` pairs:

```python
from stage import play, rgb

BLUE, DIM, RED, PLAIN = rgb("#7699fe"), rgb("#808088"), rgb("#f06e78"), ""

def demo(stage):
    stage.footer = lambda: [[(BLUE, "> ")]]
    stage.say([(DIM, "Demo. Nothing here is real.")])
    stage.live(3, lambda t: [[(BLUE, "* "), (PLAIN, "Running the tests"), (DIM, f" {int(t)}s")]])
    stage.say([(RED, "x "), (PLAIN, "2 tests failed")], [(DIM, "  startup opens in 310 ms, expected 90")])
    stage.wait(1)

play(demo)
```

- `say` prints rows that stay, with a blank row above. They wrap. Pass `cut=True` to end them with "…" instead.
- `live` shows rows for that many seconds, then removes them. Your function gets the seconds so far.
- `footer` gives the rows that are always last, such as a prompt.
- `wait` holds for a moment.

The reader can press space to pause, r to play it again and q to quit. Quitting leaves the finished screen in their terminal.

### On a page

Use the project's own tokens, set as CSS variables. Play on load, with a small control to play again. Follow the system's light or dark setting if the project does, and respect reduced motion.

## 4. Check it yourself

Watch all of it before the reader does.

- **Terminal.** `python3 demo.py --check 44 80 120` prints every moment at those widths as plain text, then lists the rows it cut short. Read it for broken rows, for text that says nothing once cut, and for moments that never show.
- **Page.** Open it in a browser at a phone's width and a desktop's. Look at each moment and read the console.

Then compare it with what you read in step 1. Fix what differs unless the difference is the proposal.

## 5. Hand it over

Give the reader the full command or file path, ready to paste. If you can open it for them, do.

**Reply:** the command, then at most three things to look at, then what the demo shows that the real thing can't do yet. Say plainly that nothing has been built.

Then stop. Build the real thing only when the reader asks for it, and build it from the project's code, not from the demo's. When it's done, compare the two side by side and say where they differ and why.

## What the repository supplies

A repository can say where its look comes from in its `AGENTS.md`, under a `Demo` heading: the theme file, the reference program, the sizes people use. With no such heading, find them in step 1.
