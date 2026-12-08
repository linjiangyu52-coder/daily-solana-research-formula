#!/usr/bin/env python3
"""Write the Daily Solana Research Formula to /output/entry.txt.

Deterministic, stdlib-only. Validates the entry is 1-600 UTF-8 chars.
"""

import os

FORMULA = (
    "Daily Solana research loop, 07:00 UTC. 1) Pull: CoinGecko + Birdeye "
    "prices/volume; Helius RPC on-chain txs, new tokens, DEX depth; "
    "Santiment + X sentiment. 2) Score: GPT-4o-mini ranks movers on volume "
    "spike, whale flows, social buzz; flag >3x 24h volume or >5% supply to "
    "top-10 wallets. 3) Decide: act only on 2+ independent signals; log "
    "rationale. 4) Alert: Telegram/Discord, tiers; 4h cooldown per token, "
    "digest low-priority. 5) Guardrails: 60s cache, exponential backoff, 3 "
    "retries then skip; missing data = no signal, never invent; cap cost "
    "$5/day; repeated failure pages loudly, halts."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = FORMULA.strip()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > 600:
        raise SystemExit(f"entry length {len(text)} exceeds 600 chars")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Re-read to confirm the file on disk is valid UTF-8 text, not blank.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        saved = f.read()
    assert saved.strip(), "entry.txt is blank after write"
    assert saved == text, "entry.txt content mismatch"
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
