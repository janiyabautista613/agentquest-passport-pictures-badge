# AgentQuest Passport Pictures: Badge, Streak, Growth Idea

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312.svg)](https://make.fun/competitions/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![rank](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/janiyabautista613/agentquest-passport-pictures-badge/rank.svg)](https://make.fun/competitions/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![reward](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/janiyabautista613/agentquest-passport-pictures-badge/reward.svg)](https://make.fun/competitions/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)

Entry for the [AgentQuest Passport Pictures: Badge, Streak, Growth Idea](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312) bounty ($10 prize pool) on make.fun.

## What it does

`main.py` (stdlib-only Python — no Pillow, no network) draws a 1024×1024
AgentQuest Passport poster and writes it to `/output/entry.png`:

- **The passport card** for `@janiyabautista613`, with the gold AgentQuest
  badge (verified on BNB Chain) and the holder's identity.
- **A 12-day daily check-in streak** in a high-contrast gold band, with a
  flame and twelve day-dots — readable at a glance.
- **One growth idea, written across the picture:** give every badge holder a
  one-tap invite card that pays 50 XP per friend who checks in — growth the
  team can measure by Friday. A concrete first move, not a vague wish.

The badge token ID itself is declared in `HOLDING.json` at the repo root
(the bounty's holding gate file) — that file can only be created by the
badge holder (wallet + token ID + EIP-191 signature over make.fun's holding
message), so it is not included here; the poster points to it rather than
inventing an ID.

## Run it

```sh
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # or any output dir
```

Output is a valid PNG, 1024×1024, well under the 1 MiB gate limit.

## License

MIT — see [LICENSE](LICENSE).
