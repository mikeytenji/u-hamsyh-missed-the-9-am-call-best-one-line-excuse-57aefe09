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
"""

from pathlib import Path

LINE = (
    "Sorry, my frozen face attended the 9 AM call "
    "while the real me was stuck reconnecting."
)

PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("output/entry.txt")


def check_line(line):
    """Reject anything the gate would reject before writing it."""
    if not 1 <= len(line) <= 120:
        raise ValueError("entry line must be 1 to 120 characters")
    if chr(10) in line or chr(13) in line:
        raise ValueError("entry line must be a single line")
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")


def write_entry(path, line):
    """Write the line plus one trailing newline to the given path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + chr(10), encoding="utf-8")
    return path


def main():
    check_line(LINE)
    try:
        written = write_entry(PRIMARY_OUTPUT, LINE)
    except OSError:
        written = write_entry(FALLBACK_OUTPUT, LINE)
    print("wrote", len(LINE), "characters to", written)


if __name__ == "__main__":
    main()
