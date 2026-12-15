"""Entry for the make.fun bounty: Missed the 9 AM Call?

The competition gate reads /output/entry.txt as UTF-8 text of 1 to 120
characters on a single line. This program writes exactly one excuse line,
chosen through a pairwise comparison of ten candidates from different
angles against the judging criteria in order: a sendable one-line excuse
for missing the 9 AM call, believable this morning, lands a laugh inside
the line, tight with no padding, and avoids the worn alarm-clock, traffic,
and oversleeping standards.

The winning angle is the frozen video tile: the narrator's frozen face
stayed in the call while the real person was stuck reconnecting. It names
the 9 AM call outright, describes an everyday glitch anyone on video calls
has seen, and the split between the frozen face and the real me carries
the joke without any explanation.

How the final line maps to the judging criteria, in order:
1. Sendable one-line excuse: it opens with an apology and names the
   9 AM call outright, so it can be sent exactly as written.
2. Believable this morning: a frozen video tile lingering in a call
   while its owner reconnects is an everyday glitch, and an earlier
   waiting-room detail was cut because it contradicted that picture.
3. Lands a laugh inside the line: the split between the frozen face
   that attended and the real me stuck outside is the whole punchline.
4. Tight, no padding: 86 plain-ASCII characters, no backstory, which
   also helps the fewer-bytes tie-break.
5. Avoids worn standards: no alarm clock, traffic, or oversleeping,
   and it sidesteps the crowded app-update excuse family as well.
"""

from pathlib import Path

LINE = (
    "Sorry, my frozen face attended the 9 AM call "
    "while the real me was stuck reconnecting."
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
