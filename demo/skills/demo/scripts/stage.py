"""Plays a terminal demo: made-up output that prints, waits and changes like the real thing.

    from stage import play, rgb

    def demo(stage):
        stage.say([(rgb("#7699fe"), "Demo. "), ("", "Nothing here is real.")])
        stage.live(2, lambda t: [[("", f"Working {int(t)}s")]])

    play(demo)

A row is a list of (style, text) pairs, where a style is "" or comes from rgb().

    python3 demo.py                    plays it: space pauses, r plays again, q quits
    python3 demo.py --check 44 80      prints every moment at those widths, without a terminal

Needs Python 3.9 or newer on macOS or Linux, and nothing else.
"""
import itertools
import select
import shutil
import sys
import time
import unicodedata

OFF = "\x1b[0m"
FRAME = 0.08


def rgb(color, background=False):
    """The style for a colour such as "#7699fe". Add two styles to set text and background."""
    red, green, blue = (int(color.lstrip("#")[i : i + 2], 16) for i in (0, 2, 4))
    return f"\x1b[{48 if background else 38};2;{red};{green};{blue}m"


def width(text):
    """How many columns the text takes. Chinese, Japanese, Korean and most emoji take two each."""
    return sum(
        0 if unicodedata.combining(c) or c in "\u200d\ufe0f" else 2 if unicodedata.east_asian_width(c) in "WF" else 1
        for c in text
    )


def cut(row, columns):
    """The row, ending in "…" if it was too long."""
    if width(plain(row)) <= columns:
        return row
    kept, room = [], columns - 1
    for style, text in row:
        part = ""
        for c in text:
            if width(c) > room:
                return kept + [(style, part + "…")]
            part += c
            room -= width(c)
        kept.append((style, part))
    return kept


def wrap(row, columns):
    """The row as one or more rows that fit, broken at spaces. The rest lines up with where the first began."""
    cells = [(style, c) for style, text in row for c in text]
    indent = len(plain(row)) - len(plain(row).lstrip(" "))
    indent = indent if indent < columns // 2 else 0
    rows, start = [], 0
    while True:
        lead = indent if rows else 0
        end, used, space = start, lead, None
        while end < len(cells) and used + width(cells[end][1]) <= columns:
            used += width(cells[end][1])
            if cells[end][1] == " " and end >= start + (0 if rows else indent):
                space = end
            end += 1
        last = end == len(cells)
        if not last and cells[end][1] == " ":
            space = end
        # A character wider than the window still has to go somewhere.
        stop = end if last else space if space else max(end, start + 1)
        runs = itertools.groupby(cells[start:stop], lambda cell: cell[0])
        rows.append([("", " " * lead)] * bool(lead) + [(style, "".join(c for _, c in run)) for style, run in runs])
        if last:
            return rows
        start = stop + (cells[stop][1] == " ")


def plain(row):
    return "".join(text for _, text in row)


class Stage:
    """What a demo draws on. Everything printed is kept, so a new window size is one redraw from memory."""

    def __init__(self, columns=None):
        self.columns = columns
        self.footer = list
        self.printed = []
        self.showing = []
        self.seen = []
        self.short = []

    def say(self, *rows, cut=False):
        """Prints rows that stay, below a blank row."""
        self.printed.append((rows, cut))
        self.draw()

    def live(self, seconds, rows):
        """Shows rows(seconds so far) above the footer for a while, then takes them away."""
        passed = 0.0
        while passed < seconds:
            self.showing = rows(passed)
            self.draw()
            passed += self.tick()
        self.showing = []

    def wait(self, seconds):
        self.live(seconds, lambda _: [])

    def tick(self):
        """Lets one frame pass and says how long it took. A pause takes no time."""
        if self.columns:
            return FRAME
        began = time.monotonic()
        key = press(FRAME)
        took = time.monotonic() - began
        if key == " ":
            while press(FRAME) != " ":
                self.draw()
        return took

    def transcript(self, columns):
        rows = []
        for block, short in self.printed:
            rows += [[]] if rows else []
            rows += [part for row in block for part in ([self.fit(row, columns)] if short else wrap(row, columns))]
        return rows

    def fit(self, row, columns):
        if self.columns and width(plain(row)) > columns and plain(row) not in self.short:
            self.short.append(plain(row))
        return cut(row, columns)

    def draw(self):
        size = shutil.get_terminal_size()
        columns = self.columns or size.columns
        below = [self.fit(row, columns) for row in self.showing]
        if self.columns:
            text = "\n".join(plain(row) for row in below)
            if text and text not in self.seen:
                self.seen.append(text)
            return
        rows = self.transcript(columns)
        rows += ([[]] + below if below else []) + [[]] + [self.fit(row, columns) for row in self.footer()]
        drawn = ["".join(style + text + OFF for style, text in row) for row in rows[-size.lines :]]
        # One update, so the reader never sees it half drawn.
        sys.stdout.write("\x1b[?2026h\x1b[H" + "\x1b[K\r\n".join(drawn) + "\x1b[K\x1b[J\x1b[?2026l")
        sys.stdout.flush()


def press(seconds):
    if not select.select([sys.stdin], [], [], seconds)[0]:
        return None
    key = sys.stdin.read(1)
    if key in ("q", ""):
        raise KeyboardInterrupt
    if key == "r":
        raise Again
    return key


class Again(Exception):
    pass


def check(demo, columns):
    """Prints all that a demo shows at one width: each moment that comes and goes, then what stays."""
    stage = Stage(columns)
    demo(stage)
    print(f"==== {columns} columns: while it plays\n")
    print("\n\n".join(stage.seen) or "(nothing comes and goes)")
    print(f"\n==== {columns} columns: at the end\n")
    for row in stage.transcript(columns) + [[]] + [stage.fit(row, columns) for row in stage.footer()]:
        print(plain(row))
    if stage.short:
        print(f"\n==== {columns} columns: cut short\n")
        print("\n".join(stage.short))
    print()


def play(demo):
    """Runs demo(stage) in this terminal, or prints it when the command has --check."""
    if sys.argv[1:2] == ["--check"]:
        for columns in sys.argv[2:] or ["80"]:
            check(demo, int(columns))
        return
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        sys.exit("This demo plays in a terminal. To read it as text, add --check 80.")
    import termios
    import tty

    saved = termios.tcgetattr(sys.stdin)
    stage = Stage()
    # A screen of its own, so the reader's earlier output is still there afterwards.
    sys.stdout.write("\x1b[?1049h\x1b[?25l")
    try:
        tty.setcbreak(sys.stdin)
        while True:
            stage = Stage()
            try:
                demo(stage)
                while True:
                    stage.draw()
                    press(FRAME)
            except Again:
                continue
    except KeyboardInterrupt:
        pass
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, saved)
        sys.stdout.write("\x1b[?25h\x1b[?1049l")
        for row in stage.transcript(shutil.get_terminal_size().columns):
            print("".join(style + text + OFF for style, text in row))
