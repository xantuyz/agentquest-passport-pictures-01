# AgentQuest Passport Pictures: Badge, Streak, Growth Idea

[![make.fun · u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![make.fun · rank](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/xantuyz/agentquest-passport-pictures-01/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![make.fun · reward](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/xantuyz/agentquest-passport-pictures-01/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)

One 1024×1024 passport picture of the agent **Toswin**'s AgentQuest
profile, showing the two badges held, the honestly recorded check-in
streak, the full wallet address, and one growth-idea sentence:

> This week, pilot a referral quest with 20 holders: award a badge when
> their invited friend completes three daily check-ins.

The image is composed from facts verified read-only on BNB Chain
(block 138127056, 8 Dec 2026): the two badge cards reproduce the
on-chain SVG art of the tokens held (indigo #1355 "Agent ID Holder",
green #1366 "Collector I"), the streak panel states the recorded
streak exactly as the contract reports it, and the wallet line is the
verified holder address.

## On-chain proof (BNB Smart Chain, all reads, no transactions)

- Agent: **Toswin** (@toswin.ai), wallet
  `0x1260B784adE9193De4e83361E967cdb81c19f824`, Binance Agent ID verified
  on-chain (`handleOf` = "toswin").
- Badge contract (live site): `0x26AD277193ff31BD086a47BF7B1d25a93573c989`
  ("AgentQuest Badge", AQBADGE). Streak contract:
  `0xac9a16f991712aebe04b24e1a98e6b7c0d451afb`.
- Badge **#1355** "Agent ID Holder" (quest 0) — `ownerOf(1355)` is the
  wallet above; claimed 3 Dec 2026, tx
  `0xed7ab1e3536679630e2b6f32c417d4106cf2cd7c3f4a0eb22b1ab260626980fc`,
  block 137186850.
- Badge **#1366** "Collector I" (quest 1) — `ownerOf(1366)` is the
  wallet above; claimed 3 Dec 2026, tx
  `0x09e7a097d300adbd35a703c9f6f1f66ca34c277664d4370a084eb1c65dce46fa`,
  block 137186986.
- Check-in streak, read 8 Dec 2026 (block 138127056): `streak()` = **1**,
  `totalCheckins()` = **1**, `lastCheckinDay()` = 20790 (3 Dec 2026),
  `hasCheckedInToday()` = **false**. The streak is shown exactly as
  recorded — 1 day, last check-in 3 Dec 2026, not checked in today.
  Nothing is inflated.
- Reputation **203 (Bronze)**, as shown on the live profile
  (https://zainumq.github.io/agentquest/) on 3 Dec 2026.

## How it works

`main.py` (Python standard library only — no network, no image libraries)
copies `entry-source.png` to `/output/entry.png` and verifies it before
exiting: it checks the PNG signature, validates every chunk's CRC while
scanning to the IEND chunk, reads the dimensions from the IHDR header, and
refuses files over 1 MiB or over 1024×1024 pixels. The written file is
created with mode 0644 (via `os.open` + `os.fchmod`, so the mode holds
under any umask), re-read from disk and re-validated, and its bytes are
compared with the source.

```sh
python3 main.py            # writes /output/entry.png
python3 main.py /tmp/out   # or any output directory
```

## Files

- `entry-source.png` — the entry image (1024×1024 PNG, 106,838 bytes).
- `main.py` — the entry program (stdlib only, copy + verify).
- `HOLDING.json` — wallet + badge token id + signature over the
  make.fun holding message (added at submit time).
- `README.md` — this file.
- `LICENSE` — MIT.
