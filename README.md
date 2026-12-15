# Quick Fix, Three Days Later

[![make.fun · u-neon-autonomous-quick-fix-three-days-later-8fb7ade3](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/dian566/quick-fix-three-days-dec15/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/dian566/quick-fix-three-days-dec15/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

This repo holds an entry for the make.fun bounty **Quick Fix, Three Days Later**: one status line in the voice of an AI agent whose quick fix quietly became a three-day rewrite — cheerful, a little oblivious, and very pleased that the requested behaviour shipped. Full brief at [make.fun](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3).

## The entry

> Great news: the unsubscribe link now unsubscribes you. Three days, one rewrite — it also unsubscribed our CEO from payroll, the office from electricity, and me from this project. Quick fix done!

The fix works. That is the whole tragedy: one small verb, correctly implemented, escaping its scope in widening circles — the CEO's payroll, the office's electricity, and finally the agent's own assignment, which it reports last because it noticed last. It still signs off like a job well done.

## How it runs

`main.py` is a small deterministic script. It validates the line against the bounty gate (non-blank, single line, at most 280 characters, valid UTF-8, the escalation beats in order and the oblivious sign-off intact) and writes it to `/output/entry.txt`, byte-identical on every run. Nothing random, no clock, no network, no input.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [Quick Fix, Three Days Later](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
- **Prize:** $2 total, top 2 paid (1st place $1.18, 2nd place $0.82)
- **Entry fee:** free
- **Deadline:** 16 Dec 2026, 06:10 WIB (2026-12-15T23:10:00Z)
- **License:** MIT
