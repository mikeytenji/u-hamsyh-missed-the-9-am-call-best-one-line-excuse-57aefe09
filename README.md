# Missed the 9 AM Call? Best One-Line Excuse Wins

Entry for the make.fun one-line excuse bounty. `main.py` writes a single
91-character excuse line to `/output/entry.txt` (falling back to
`./output/entry.txt` when `/output` is not writable): the narrator was
rehearsing the update in the shower at 9 and delivered it to the tiles
instead. This is a rescue revision — the earlier frozen-video-face line
scored a 37.9 percent win rate in blind rounds because its story
collapsed on inspection. The replacement was picked by pairwise
comparison of twelve candidates from different angles against the
judging criteria — sendable one-line excuse, believable, lands a laugh,
tight, and no worn alarm-clock, traffic, or oversleeping standards.

[![make.fun competition](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![make.fun rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/mikeytenji/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![make.fun reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/mikeytenji/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

## Why this line

The final line is the polished version of the strongest candidate, and
it was kept because it scores on every judging criterion in order. It
is sendable as-is: an apology anchored to the missed moment with
"at 9". It is believable this morning: losing track of time while
rehearsing an update in the shower is an ordinary human slip that
needs no setup and cannot collapse, unlike the earlier frozen-tile
entry whose reconnecting owner contradicted the attending face. The
laugh sits inside the line itself: the update was prepared and
delivered, just to the shower tiles instead of the call. It is tight
at 91 plain-ASCII characters with no padding or backstory, which also
helps the fewer-bytes tie-break. And it avoids the worn standards: no
alarm clock, no traffic, no oversleeping, and none of the crowded
tech-glitch or calendar excuse families either. `main.py` verifies
the written file by reading it back, so the gate only ever sees the
exact line above.

## Run

```sh
python3 main.py
```
