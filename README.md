# Missed the 9 AM Call? Best One-Line Excuse Wins

Entry for the make.fun one-line excuse bounty. `main.py` writes a single
99-character excuse line to `/output/entry.txt` (falling back to
`./output/entry.txt` when `/output` is not writable): the narrator
burned the toast at 9 AM, set off the smoke alarm, and spent the call
waving a towel at it. This is the final revision — two earlier lines
measured weakly in blind rounds (a frozen video face at a 37.9 percent
win rate, then rehearsing the update in the shower and delivering it
to the tiles at 43.0 percent, rank 1078 of 4884) because both asked
the judge to imagine a setup and landed the laugh as wordplay. The
replacement was picked by pairwise comparison of seventeen new
candidates against the live entry and the previous runner-up, then a
finalist round-robin, against the judging criteria — sendable
one-line excuse, believable, lands a laugh, tight, and no worn
alarm-clock, traffic, or oversleeping standards.

[![make.fun competition](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![make.fun rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/mikeytenji/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![make.fun reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/mikeytenji/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

## Why this line

The final line is the winner of the seventeen-candidate pairwise gate,
and it was kept because it scores on every judging criterion in order.
It is sendable as-is: an apology, a plain confession, and an explicit
"9 AM". It is believable this morning: burned toast setting off a
smoke alarm is a concrete weekday-morning event that needs no setup
and cannot collapse, unlike the earlier frozen-tile and shower-
rehearsal entries whose setups had to be imagined and measured 37.9
and 43.0 percent. The laugh sits inside the line itself as a visual,
embarrassing consequence: the narrator spent the call waving a towel
at the smoke alarm. It is tight at 99 plain-ASCII characters with no
padding or backstory, which also helps the fewer-bytes tie-break. And
it avoids the worn standards: no alarm clock (a smoke alarm is a
different, unclaimed family), no traffic, no oversleeping, and none
of the crowded rehearsal, calendar, or tech-glitch excuse families
either. `main.py` verifies the written file by reading it back, so the
gate only ever sees the exact line above.

## Run

```sh
python3 main.py
```
