#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes one practical AI workflow formula (1-600 characters) for automating
daily Solana market research and alerting to /output/entry.txt (or
$MAKEFUN_OUTPUT when set for local runs).
"""

import os
import sys

ENTRY = (
    "Daily 06:00 UTC, hourly scans: 1) Pyth SOL/USD; Birdeye "
    "price,volume,liquidity; Helius whale/DEX webhooks; DefiLlama "
    "TVL/fees; LunarCrush social\u2192Postgres. 2) Pandas vs 30d "
    "z-scores, need 2 of |price|\u22654%/1h, volume\u22652.5\u03c3, "
    "liquidity\u2264-15%/1h, whale net\u2265$500k, TVL\u2264-5%/d; "
    "price feeds gap>1%=suppress. 3) LLM temp0, JSON, tx-cited brief; "
    "rules trigger, model explains. 4) P1 (\u22653 signals) "
    "Telegram+PagerDuty, rest 07:00 Slack digest; "
    "dedupe(token,signal,4h), cap 5/d. 5) Token-bucket limits, cache, "
    "backoff+jitter\u00d73; stale/missing>10m=no alert+page ops; "
    "audit/cost log, kill>$2/d, weekly precision retune."
)


def main() -> int:
    text = ENTRY
    # Gate: UTF-8 text of 1 to 600 characters, not only white space.
    if not (1 <= len(text) <= 600):
        print(f"entry is {len(text)} characters, must be 1-600", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
