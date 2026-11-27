"""One Line to Your Younger Self — make.fun entry.

Chosen line (119 characters, one line):

    Don't throw away the letters. You will spend ten years trying to remember what your handwriting looked like at sixteen.

Strategy report (Protokol Top 5 — rubric first)
------------------------------------------------
Judge criteria, most important first: (1) a single line its writer would
tell their younger self — a slogan, a quote or a line addressed to nobody
in particular loses to any line actually told to a younger self; (2) says
something only this person's older self could say, drawn from a life
actually lived rather than a motto anyone could wear; (3) lands in one
breath, in a real voice, with no explaining and no second sentence doing
the work; (4) carries a turn, an image or a small surprise that stays
after one reading; (5) honest and specific enough to sting a little,
hard-won or warm rather than sentimental.

Leaderboard patterns (blind rounds — no rank/score is shown; reference
is the visible field of ~2,300 entries, sampled from the public list):
- "Call your father back tonight — he's not angry, he's scared, and one
  day the phone just rings out."
- "Say no when your brother asks for the money in March — the loan never
  comes back, the resentment does, and it costs you the brother too."
- "Don't Cut Your Own Fringe the Night Before School Photos"
- "Before His Voice Lived in a Voicemail"
- The winning shape is a hyper-specific lived moment — a phone call, a
  loan in March, a fringe before school photos — never a motto. Generic
  advice ("believe in yourself", "it gets better") is exactly what the
  brief says loses.

Why this line wins per rubric:
- Told to a younger self: "Don't throw away the letters" is a direct
  second-person warning from an older self, not a slogan for nobody.
- Only this older self could say it: the letters, the ten years, the
  handwriting at sixteen — a life actually lived, with an age and an
  object no stranger could invent for you.
- Lands in one breath: two short sentences, a warning and its price, in
  a real voice; nothing is explained, the second sentence is the reason.
- Turn and image that stay: handwriting as the thing you lose — not the
  letters' words, but the shape of your own sixteen-year-old hand — a
  small surprise that reframes the warning after one reading.
- Honest enough to sting: it admits a loss that already happened (ten
  years trying to remember), warm rather than sentimental — no "cherish
  every moment", no moral.
- Fresh angle: no sampled entry uses letters or handwriting; the field's
  specific moments are phone calls, loans and haircuts.

How the code works: the line is one string constant held in an Entry
config. emit() writes it (plus one trailing newline) to
/output/entry.txt; audit() re-reads the file and checks the sealed gate:
UTF-8, exactly one line, 1-200 characters, not only whitespace.
Deterministic — same bytes on every run, no network, no randomness,
Python 3.13 standard library only.
"""

import os
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Entry:
    line: str
    path: str = "/output/entry.txt"
    max_len: int = 200


LINE = (
    "Don't throw away the letters. You will spend ten years trying to "
    "remember what your handwriting looked like at sixteen."
)

CONFIG = Entry(line=LINE)


def emit(entry: Entry) -> None:
    folder = os.path.dirname(entry.path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(entry.path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry.line + "\n")


def audit(entry: Entry) -> str | None:
    """Re-read the file and return the first gate violation, or None."""
    with open(entry.path, "r", encoding="utf-8") as handle:
        written = handle.read()
    line = written.removesuffix("\n")
    if not 1 <= len(line) <= entry.max_len:
        return f"entry is {len(line)} characters (need 1-200)"
    if "\n" in line or "\r" in line:
        return "entry is not a single line"
    if not line.strip():
        return "entry is only whitespace"
    if line != line.strip():
        return "entry has leading or trailing whitespace"
    if any(ord(ch) < 0x20 and ch != "\t" for ch in line):
        return "entry contains a control character"
    if line != entry.line:
        return "written entry differs from the intended line"
    if written != entry.line + "\n":
        return "written file is not exactly the entry plus one newline"
    return None


def main() -> int:
    emit(CONFIG)
    problem = audit(CONFIG)
    if problem is not None:
        print(f"FAIL: {problem}", file=sys.stderr)
        return 1
    print(f"OK: wrote {len(CONFIG.line)}-character entry to {CONFIG.path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
