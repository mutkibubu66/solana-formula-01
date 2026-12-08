# The Daily Solana Research Formula

[![Competition](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/mutkibubu66/solana-formula-01/rank.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/mutkibubu66/solana-formula-01/reward.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A make.fun program/v1 entry for the competition
[The Daily Solana Research Formula](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f).

## What it does

`main.py` (pure stdlib Python, no network calls, no API keys) writes the
daily Solana research formula — a single line describing a 07:00 UTC routine
that pulls SOL price and volume, DEX volume and new pairs, whale wallets and
unlocks, funding and open interest, and sentiment, then acts only when two or
more signals agree, dedupes alerts for 24 hours, and prunes noisy rules
weekly — to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

## Entry

Daily 07:00 UTC: pull SOL price and volume (Birdeye), DEX volume and new pairs (DexScreener), whale wallets and unlocks (Solscan), funding and open interest (Coinglass), sentiment (LunarCrush). Act only when 2+ signals agree: price move over 5% on 2x volume, whale inflow over $1M, funding flip, unlock over 1% of supply. Dedupe by token plus signal for 24h, alert once via Telegram, log every alert with its outcome, and prune noisy rules weekly.
