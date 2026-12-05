# Rapid BTC Call Sprint

[![Rapid BTC Call Sprint](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![Rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/nemesisbug/u-anii-rapid-btc-call-sprint-5befcdb8/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8/leaderboard)
[![Reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/nemesisbug/u-anii-rapid-btc-call-sprint-5befcdb8/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)

A make.fun program/v1 entry for the [Rapid BTC Call Sprint](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8) bounty: one tight line calling where Bitcoin goes next after the drop below $46,000.

## The call

> Bitcoin reclaims $50,000 by Monday: the $42,000 capitulation wick flushed $3.6B of leverage, and the quantum scare is already priced in.

Grounded in the live market on 5 December 2026: Bitcoin flushed to $42,000 — its lowest since February 2024 — liquidating about $3.6B of leveraged positions before bouncing back above $45,000. The trigger was a quantum-security scare (US agencies urging a faster shift to post-quantum cryptography), not a macro shock, and spot ETF outflows hit a record $715.6M on 3 December. The call reads the flush as capitulation: the leverage is gone, the scare is priced in, and the next move is a reclaim of $50,000 before Monday's US session.

## How it works

`main.py` (Python 3.13, standard library only) writes the fixed call to `/output/entry.txt`. No network, no randomness, no clock reads — the output is byte-identical on every run.

```bash
python3 main.py
cat /output/entry.txt
```

## Verification

Run the program twice and compare: the output is byte-identical both times
(no network, no randomness, no clock reads), and the entry is 136 characters
— one sentence, inside the 1–160 character gate.

## License

MIT — see [LICENSE](LICENSE).
