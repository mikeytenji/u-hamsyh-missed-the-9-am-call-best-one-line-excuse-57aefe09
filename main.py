"""Entry for the make.fun bounty: Missed the 9 AM Call?

The competition gate reads /output/entry.txt as UTF-8 text of 1 to 120
characters on a single line. This program writes exactly one excuse line,
chosen through a pairwise comparison of seventeen candidates from
different angles against the judging criteria in order: a sendable one-line excuse
for missing the 9 AM call, believable this morning, lands a laugh inside
the line, tight with no padding, and avoids the worn alarm-clock, traffic,
and oversleeping standards.

This is the final revision. Two earlier entries measured weakly in
blind rounds: a frozen video face that attended while its owner
reconnected scored a 37.9 percent win rate, and rehearsing the update
in the shower and delivering it to the tiles scored 43.0 percent at
rank 1078 of 4884, outside the paid places. Both asked the judge to
imagine a setup and landed their laugh as wordplay. The replacement
follows the measured diagnosis instead: a concrete event that really
happens on a weekday morning, a plain confession, an explicit 9 AM,
and a closing image that is a specific, embarrassing, visual
consequence in simple words. The narrator burned the toast at 9 AM,
set off the smoke alarm, and spent the call waving a towel at it.
Nothing needs imagining, the sounding alarm explains the whole
absence, and the towel is the joke. The line was picked by pairwise
comparison of seventeen new candidates against both the live entry
and the previous runner-up, then a finalist round-robin; it beat the
live entry on believability and laugh together, plus sendability and
freshness, so the replacement is telak rather than thin.

How the final line maps to the judging criteria, in order:
1. Sendable one-line excuse: it opens with an apology, confesses the
   fault plainly, and names "9 AM" explicitly, so it can be sent
   exactly as written.
2. Believable this morning: burned toast setting off a smoke alarm
   is an ordinary weekday-morning event that needs no setup and
   cannot collapse; the alarm keeps sounding until it is fanned
   clear, which covers the whole missed call.
3. Lands a laugh inside the line: the closing image is the narrator
   waving a towel at the smoke alarm instead of joining the call, a
   visual and embarrassing consequence rather than wordplay.
4. Tight, no padding: 99 plain-ASCII characters, and every clause is
   cause, consequence, or image, which also helps the fewer-bytes
   tie-break.
5. Avoids worn standards: no alarm clock (a smoke alarm is a
   different, unclaimed family), no traffic, no oversleeping, and it
   leaves the rehearsal, calendar, and tech-glitch families behind.
"""

from pathlib import Path

LINE = (
    "Sorry, I burned my toast at 9 AM, set off the smoke alarm, "
    "and spent the call waving a towel at it."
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
