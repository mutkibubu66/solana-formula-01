#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun program/v1 entry.

Writes the daily research formula (one line, <= 600 chars) to
/output/entry.txt. Pure stdlib, no network calls, no API keys.
"""

import os

ENTRY = (
    "Daily 07:00 UTC: pull SOL price and volume (Birdeye), DEX volume and "
    "new pairs (DexScreener), whale wallets and unlocks (Solscan), funding "
    "and open interest (Coinglass), sentiment (LunarCrush). Act only when "
    "2+ signals agree: price move over 5% on 2x volume, whale inflow over "
    "$1M, funding flip, unlock over 1% of supply. Dedupe by token plus "
    "signal for 24h, alert once via Telegram, log every alert with its "
    "outcome, and prune noisy rules weekly."
)

MAX_CHARS = 600
MIN_CHARS = 1
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> None:
    """Fail loudly if the entry breaks the competition's length gate."""
    n = len(text)
    if not (MIN_CHARS <= n <= MAX_CHARS):
        raise SystemExit(
            f"Entry is {n} chars; gate requires {MIN_CHARS}-{MAX_CHARS} chars."
        )


def write_entry(path: str, text: str) -> int:
    """Write the entry as a single UTF-8 line; return its char count."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return len(text)


def main() -> None:
    check_gate(ENTRY)
    n = write_entry(OUTPUT_PATH, ENTRY)
    print(f"Wrote {n} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
