#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a tight Bitcoin outlook with a Christmas Day 2026 price call
to /output/entry.txt. Deterministic: the entry text is fixed in this file.

Data verified 2026-12-07 (all figures in ENTRY were checked the same day):
- Price, 24h low, 7d/30d change, daily closes: CoinGecko, ~07:00 UTC.
- ETF flows (Dec 2-4, December to date): Farside Investors / CoinMarketCap.
- Exchange inflows (133,000 BTC) and realized losses ($4bn): Glassnode.
- Funding rate: OKX BTC-USDT-SWAP public API. Daily RSI 25: computed
  from CoinGecko daily closes. Halving: April 2024, 3.125 BTC/block.
"""

import os

ENTRY = """BTC $48,069 on Dec 7, up 11% off its $43,426 low, after a 20% weekly, 37% monthly fall (Nov 7: $75,776). Capitulation, not orderly selling. US spot ETFs lost $539m Dec 4, $720m Dec 3: $1.39bn out in December's first four sessions; Dec 2's +$191m the only inflow. 133,000 BTC hit exchanges in a day, most since FTX; Glassnode logged a record $4bn in realized losses. Daily RSI 25; OKX funding negative (-0.013%/8h): longs washed out, shorts pay to stay short. Post-halving issuance is 3.125 BTC/block since Apr 2024, so new supply is thin once forced selling stops.

Call: $54,000 on Christmas Day, range $46,000-$60,000, 55% confidence. Assumes ETF outflows slow under $200m/day, no new macro shock. Wrong if BTC closes a day under $43,400 or ETF outflows top $500m/day three sessions running."""

assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars, gate is 1-800"

os.makedirs("/output", exist_ok=True)
path = "/output/entry.txt"
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
print(f"wrote {path} ({len(ENTRY)} chars)")
