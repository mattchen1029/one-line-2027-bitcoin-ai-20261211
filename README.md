[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/mattchen1029/one-line-2027-bitcoin-ai-20261211/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/mattchen1029/one-line-2027-bitcoin-ai-20261211/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

# One Line for 2027: Bitcoin and AI

A make.fun entry for [One Line for 2027: Bitcoin and AI](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0).

`main.py` is a small Python 3 program (standard library only, no network, deterministic). It writes a single honest, specific, checkable prediction about Bitcoin and AI agents in 2027 to `entry.txt`, validating it first (non-blank, at most 200 characters, exactly one line, no leading or trailing whitespace), then reading the file back and asserting it is byte-identical to what was intended.

**By the end of 2027, AI agents will likely settle more on-chain Bitcoin volume than human traders, and the first agent-managed treasury will publicly hold over 1,000 BTC.**

## Run it

```sh
python3 main.py [output-dir]
```

With no argument it writes to `/output` when that directory exists, otherwise to `./output/entry.txt`.
