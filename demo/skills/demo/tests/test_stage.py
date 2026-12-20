"""Tests for stage.py. The last one plays a demo in a real pseudo-terminal."""
import fcntl
import os
import pty
import select
import struct
import subprocess
import sys
import tempfile
import termios
import time
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import stage  # noqa: E402

DEMO = """
from stage import play
def demo(s):
    s.footer = lambda: [[("", "> ")]]
    s.say([("", "Nothing here is real, and this row is long enough to wrap.")])
    s.live(0.3, lambda t: [[("", "Working on something with a long name")]])
    s.say([("", "Finished")])
play(demo)
"""


def text(rows):
    return [stage.plain(row) for row in rows]


class Rows(unittest.TestCase):
    def test_wraps_at_spaces_and_keeps_the_indent(self):
        self.assertEqual(text(stage.wrap([("", "  one two "), ("x", "three")], 9)), ["  one two", "  three"])

    def test_breaks_a_word_that_never_fits(self):
        self.assertEqual(text(stage.wrap([("", "abcdefgh")], 3)), ["abc", "def", "gh"])

    def test_an_indent_wider_than_the_window_still_ends(self):
        self.assertEqual("".join(text(stage.wrap([("", "      abc")], 4))).replace(" ", ""), "abc")

    def test_counts_wide_characters_as_two_columns(self):
        self.assertEqual(stage.width("日本"), 4)
        self.assertEqual(text([stage.cut([("", "日本語")], 5)]), ["日本…"])

    def test_cuts_across_styles(self):
        self.assertEqual(stage.cut([("a", "one"), ("b", "two")], 5), [("a", "one"), ("b", "t…")])


class Playing(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.demo = Path(folder.name) / "demo.py"
        self.demo.write_text(DEMO)
        self.env = {**os.environ, "PYTHONPATH": str(SCRIPTS), "TERM": "xterm-256color"}

    def test_check_prints_each_moment_and_what_was_cut(self):
        command = [sys.executable, self.demo, "--check", "20"]
        out = subprocess.run(command, env=self.env, capture_output=True, text=True, check=True).stdout
        self.assertIn("while it plays\n\nWorking on somethin…", out)
        self.assertIn("Nothing here is\nreal, and this row", out)
        self.assertIn("cut short\n\nWorking on something with a long name", out)

    def test_redraws_on_a_resize_and_puts_the_terminal_back(self):
        main, side = pty.openpty()
        self.addCleanup(os.close, main)

        def size(columns):
            fcntl.ioctl(side, termios.TIOCSWINSZ, struct.pack("HHHH", 24, columns, 0, 0))

        def until(want):
            seen, end = b"", time.monotonic() + 10
            while want not in seen:
                self.assertLess(time.monotonic(), end, seen[-400:])
                if select.select([main], [], [], 0.1)[0]:
                    seen += os.read(main, 65536)
            return seen

        size(80)
        before = termios.tcgetattr(side)
        env = {k: v for k, v in self.env.items() if k not in ("COLUMNS", "LINES")}
        process = subprocess.Popen([sys.executable, self.demo], stdin=side, stdout=side, env=env)
        self.addCleanup(process.wait)
        self.addCleanup(process.kill)
        until(b"Finished")
        size(20)
        until(b"real, and this row\x1b[0m")
        os.write(main, b"q")
        self.assertIn(b"\x1b[?1049l", until(b"Finished\x1b[0m\r\n"))
        self.assertEqual(process.wait(10), 0)
        self.assertEqual(termios.tcgetattr(side), before)
        os.close(side)


if __name__ == "__main__":
    unittest.main()
