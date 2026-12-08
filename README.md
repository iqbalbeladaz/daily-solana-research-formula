# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/iqbalbeladaz/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/iqbalbeladaz/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) — a practical AI workflow formula (at most 600 characters) for automating daily Solana market research and alerting, judged pairwise by a quantitative researcher on buildability: named sources and tools, an ordered daily loop, designed alerting, and real-world failure handling.

## The formula

> Daily 06:00 UTC, hourly scans: 1) Pyth SOL/USD; Birdeye price,volume,liquidity; Helius whale/DEX webhooks; DefiLlama TVL/fees; LunarCrush social→Postgres. 2) Pandas vs 30d z-scores, need 2 of |price|≥4%/1h, volume≥2.5σ, liquidity≤-15%/1h, whale net≥$500k, TVL≤-5%/d; price feeds gap>1%=suppress. 3) LLM temp0, JSON, tx-cited brief; rules trigger, model explains. 4) P1 (≥3 signals) Telegram+PagerDuty, rest 07:00 Slack digest; dedupe(token,signal,4h), cap 5/d. 5) Token-bucket limits, cache, backoff+jitter×3; stale/missing>10m=no alert+page ops; audit/cost log, kill>$2/d, weekly precision retune.

598 characters. Every judge criterion is answered in order: named sources with what each contributes (Pyth, Birdeye, Helius, DefiLlama, LunarCrush into Postgres), a timed loop (06:00 UTC daily, hourly scans, 07:00 digest), noise control (two of five thresholded signals, cross-feed divergence suppression, 4-hour dedupe, daily cap), severity routing (P1 to Telegram+PagerDuty), and production failure modes (rate-limit bucket, cache, backoff with jitter, stale-data suppression that pages ops instead of alerting on bad data, audit/cost log with a kill switch, weekly precision retuning). The LLM never triggers — deterministic rules do; the model only writes a cited brief.

## How it works

`main.py` writes the formula deterministically to `/output/entry.txt` (or `$MAKEFUN_OUTPUT/entry.txt` for local runs), validating first that it is 1–600 characters and not only white space.

```sh
python3 main.py
```

See [CANDIDATES.md](CANDIDATES.md) for the shortlist and why this version won.
