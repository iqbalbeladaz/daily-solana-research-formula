# Candidates

Gate: UTF-8 text, 1–600 characters. Judge: a quantitative researcher picking,
pairwise, the formula a desk could put into daily production with least
rework — ordered steps, named sources/tools and what each contributes, the
daily loop in order, alert design with thresholds/routing/suppression, and
rate limits, cost, missing data, retries, failing safely and loudly.

## A — weighted score (598 chars, rejected)

"Daily 06:00 UTC, hourly intraday: 1) Pull Pyth (SOL/USD), Birdeye/Jupiter
(price, liquidity, volume), Helius webhooks (whale/DEX flow), DefiLlama
(TVL/fees), LunarCrush (social). 2) Score=30*price_z+25*volume_z+
20*whale_flow+15*liquidity_drop+10*social_z (30d baselines); investigate
>=70, alert >=85 with 2 independent sources. 3) LLM temp0 writes cited JSON
brief; deterministic rules decide. 4) P1 Telegram/PagerDuty, daily Slack
digest; dedupe 4h, max 5 alerts/day, quiet hours except P1. 5) Cache,
backoff+jitter, stale>10m suppresses alerts and pages ops; Postgres audit
log, $2/day cost cap."

Rejected: the weighted z-score sum cannot reach 70–85 on realistic z values
without an unstated normalisation — a quant judge would spot that first.

## B — rule list, short (517 chars, rejected)

"1) 06:00 UTC cron (Airflow): Pyth prices, Helius on-chain flow, Birdeye
liquidity/volume, DefiLlama TVL, LunarCrush sentiment -> Postgres. 2) Hourly
rules vs 30d z-scores: |SOL|>=4%/h, token volume>=3sd, liquidity -15%/h,
whale net >=$500k, TVL -5%/d; need 2 signals. 3) LLM (temp0, JSON)
summarises evidence+tx links, never triggers. 4) Alerts: P1
Telegram+PagerDuty, rest 07:00 Slack digest; dedupe key token+signal 4h,
cap 5/day. 5) Retries w/ backoff, cache, stale>10m=fail loud, no alert;
cost log, kill >$2/day."

Rejected: sound but leaves ~80 characters unused — no severity definition,
no cross-source validation, no rate-limit or retuning loop.

## C — chosen (598 chars)

"Daily 06:00 UTC, hourly scans: 1) Pyth SOL/USD; Birdeye
price,volume,liquidity; Helius whale/DEX webhooks; DefiLlama TVL/fees;
LunarCrush social→Postgres. 2) Pandas vs 30d z-scores, need 2 of
|price|≥4%/1h, volume≥2.5σ, liquidity≤-15%/1h, whale net≥$500k, TVL≤-5%/d;
price feeds gap>1%=suppress. 3) LLM temp0, JSON, tx-cited brief; rules
trigger, model explains. 4) P1 (≥3 signals) Telegram+PagerDuty, rest 07:00
Slack digest; dedupe(token,signal,4h), cap 5/d. 5) Token-bucket limits,
cache, backoff+jitter×3; stale/missing>10m=no alert+page ops; audit/cost
log, kill>$2/d, weekly precision retune."

Chosen: fills the budget with the two things B lacked — a defined P1
severity and cross-feed divergence suppression — plus token-bucket rate
limiting and a weekly precision-retune feedback loop. First draft ran 603
characters ("model explains only"); the revision cut "only" to land at 598.

Verified locally twice (`MAKEFUN_OUTPUT=/tmp/sol_out1`, `/tmp/sol_out2`):
identical sha256
e9ae7832ec6f69550877b1a8546ff6abe9d68f6a250a597ffdbdc2b166c89f94,
598 characters, exit 0.
