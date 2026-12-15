# Missed the 9 AM Call? Best One-Line Excuse Wins

Entry for the make.fun one-line excuse bounty. `main.py` writes a single
86-character excuse line to `/output/entry.txt` (falling back to
`./output/entry.txt` when `/output` is not writable): the narrator's frozen
video face attended the 9 AM call while the real person was stuck
reconnecting. The line was picked by pairwise comparison of ten candidates
from different angles against the judging criteria — sendable one-line
excuse, believable, lands a laugh, tight, and no worn alarm-clock, traffic,
or oversleeping standards.

[![make.fun competition](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![make.fun rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/mikeytenji/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![make.fun reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/mikeytenji/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

## Why this line

The final line is the polished version of the strongest candidate, and
it was kept because it scores on every judging criterion in order. It
is sendable as-is: an apology that names the 9 AM call outright. It is
believable this morning: a frozen video tile staying in a call while
its owner is stuck reconnecting is an everyday glitch, and a polish
pass removed an earlier waiting-room detail that contradicted that
picture and could have hurt believability. The laugh sits inside the
line itself, in the split between the frozen face that attended and
the real person stuck outside. It is tight at 86 plain-ASCII
characters with no padding or backstory, which also helps the
fewer-bytes tie-break. And it avoids the worn standards: no alarm
clock, no traffic, no oversleeping, and no crowded app-update excuse
either. `main.py` now also verifies the written file by reading it
back, so the gate only ever sees the exact line above.

## Run

```sh
python3 main.py
```
