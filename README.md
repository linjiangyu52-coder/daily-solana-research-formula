# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/linjiangyu52-coder/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/linjiangyu52-coder/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A small program that writes a practical AI workflow formula for automating
daily Solana market research and alerting. Running `main.py` writes the
formula to `/output/entry.txt` (590 characters, within the 1–600 limit).

## The formula

> Daily Solana research loop, 07:00 UTC. 1) Pull: CoinGecko + Birdeye prices/volume; Helius RPC on-chain txs, new tokens, DEX depth; Santiment + X sentiment. 2) Score: GPT-4o-mini ranks movers on volume spike, whale flows, social buzz; flag >3x 24h volume or >5% supply to top-10 wallets. 3) Decide: act only on 2+ independent signals; log rationale. 4) Alert: Telegram/Discord, tiers; 4h cooldown per token, digest low-priority. 5) Guardrails: 60s cache, exponential backoff, 3 retries then skip; missing data = no signal, never invent; cap cost $5/day; repeated failure pages loudly, halts.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

Requires only Python 3 (standard library, no dependencies). The program
creates `/output` if needed and validates the entry length before writing.

## License

MIT — see [LICENSE](LICENSE).
