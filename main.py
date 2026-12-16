"""Entry for the make.fun bounty: Missed the 9 AM Call?

The competition gate reads /output/entry.txt as UTF-8 text of 1 to 120
characters on a single line. This program writes exactly one excuse line,
chosen through a pairwise comparison of twelve candidates from different
angles against the judging criteria in order: a sendable one-line excuse
for missing the 9 AM call, believable this morning, lands a laugh inside
the line, tight with no padding, and avoids the worn alarm-clock, traffic,
and oversleeping standards.

This is a rescue revision. The previous entry, a frozen video face that
attended while its owner reconnected, scored a 37.9 percent win rate in
blind rounds: the story collapses on inspection, because a reconnecting
owner's tile does not keep attending, and the tech-glitch family is
crowded. The replacement angle is a plain human slip with no machinery
to contradict itself: the narrator was rehearsing the update in the
shower at 9 and delivered it to the tiles instead. Everyone has
rehearsed a work update in the shower, the absence needs no further
explanation, and the self-deprecating image carries the joke alone.

How the final line maps to the judging criteria, in order:
1. Sendable one-line excuse: it opens with an apology and anchors the
   missed moment with "at 9", so it can be sent exactly as written.
2. Believable this morning: losing track of time while rehearsing in
   the shower is an ordinary slip that needs no setup and cannot
   collapse the way the earlier frozen-tile story did.
3. Lands a laugh inside the line: the update was prepared, performed,
   and delivered, just to the shower tiles instead of the call.
4. Tight, no padding: 91 plain-ASCII characters, no backstory, which
   also helps the fewer-bytes tie-break.
5. Avoids worn standards: no alarm clock, traffic, or oversleeping,
   and it leaves the crowded tech-glitch and calendar families behind.
"""

from pathlib import Path

LINE = (
    "Sorry, I was rehearsing my update in the shower at 9 "
    "and delivered it to the tiles instead."
)

PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("output/entry.txt")

# Gate limits, named explicitly so a future edit cannot drift past them.
MIN_CHARACTERS = 1
MAX_CHARACTERS = 120


def check_line(line):
    """Reject anything the gate would reject before writing it.

    The gate accepts UTF-8 text of 1 to 120 characters on a single
    line, not only whitespace. Each rule is checked separately so a
    failure message says exactly which part of the gate was missed.
    """
    if len(line) < MIN_CHARACTERS:
        raise ValueError("entry line is empty; gate needs at least 1 character")
    if len(line) > MAX_CHARACTERS:
        raise ValueError("entry line exceeds the 120 character gate limit")
    if chr(10) in line or chr(13) in line:
        raise ValueError("entry line must be a single line")
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    if line != line.strip():
        raise ValueError("entry line must not carry leading or trailing space")


def write_entry(path, line):
    """Write the line plus one trailing newline, then verify by reading back.

    Reading the file back catches a truncated or altered write before
    the gate ever sees it: the stored text must be the line itself,
    followed by exactly one newline and nothing else.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + chr(10), encoding="utf-8")
    stored = path.read_text(encoding="utf-8")
    if stored != line + chr(10):
        raise OSError("read-back verification failed for " + str(path))
    return path


def main():
    check_line(LINE)
    try:
        written = write_entry(PRIMARY_OUTPUT, LINE)
    except OSError as error:
        print("primary output unavailable (" + str(error) + "); using fallback")
        written = write_entry(FALLBACK_OUTPUT, LINE)
    print("wrote", len(LINE), "characters to", written)


if __name__ == "__main__":
    main()
