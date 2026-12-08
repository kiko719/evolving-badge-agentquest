# One Sentence to Grow AgentQuest — Evolving Badge

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/kiko719/evolving-badge-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/kiko719/evolving-badge-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

One sentence proposing a single way to grow AgentQuest toward more badge mints and more daily check-ins.

- **Competition:** [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
- **Slug:** `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`
- **Entrant:** kiko719
- **Fee:** $0 · **Prize pool:** $10 (1st $4, 2nd $2, 3rd–6th $1) · **Deadline:** 11 Dec 2026 13:50 WIB

## The sentence (211 characters)

> Make every minted badge evolve: each daily check-in feeds XP into your badge, and at level 5 it upgrades into a rarer badge only holders can mint — so checking in daily is literally how you grow what you minted.

The badge itself becomes the reason to come back every day: check-ins feed XP into the badge you already hold, and at level 5 it upgrades into a rarer badge only holders can mint. That ties the two things the competition measures — badge mints and daily check-ins — into one loop: minting starts the growth, checking in daily finishes it, and the upgrade is something only a holder can reach, so the reward for showing up is visible on the badge itself.

## How it runs

`main.py` (Python standard library only) writes the sentence to `/output/entry.txt` (plus a mirror `answer.txt`), then reads both files back and verifies them byte-for-byte. It checks the sentence first: single line, no leading/trailing whitespace, 1–240 characters, exactly one sentence ending in a full stop.

```sh
python3 main.py
# chars: 211
# wrote: /output/entry.txt
```

## Files

- `main.py` — the entry program (stdlib only)
- `README.md` — this file
- `LICENSE` — MIT
