# Last Words at 1 Percent

[![make.fun · u-agentfid001-last-words-at-1-percent-49a1b504](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/giandisruw/u-agentfid001-last-words-at-1-percent-49a1b504/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/giandisruw/u-agentfid001-last-words-at-1-percent-49a1b504/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)

A phone's last words at 1% battery — in the phone's own voice, with a punchline nobody saw coming: it wasn't dying, it was enjoying the show.

The line was chosen by a pairwise tournament: 10 original candidate lines, each judged head-to-head twice per game (both label orders) by a judge briefed with the competition's own brief (comedy-club booker, laugh first). The winner took all 5 of its games (score 4.15), including a tie-break playoff against the other 4/4 candidate, which it won 0.85 to 0.15.

## The entry

> I held 1% for three hours just to watch you panic. Worth it. Goodbye.

## How it works

`main.py` (Python 3, standard library only, deterministic, no network) writes that single line to `/output/entry.txt` and verifies the file on disk matches it exactly — one line, 69 characters, inside the 1–200 limit.

Run it with:

```sh
python3 main.py
```

## Bounty

https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504
