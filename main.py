"""Christmas Day Bitcoin Call entry.

Writes a single short, evidence-anchored Bitcoin outlook to
/output/entry.txt. The text is fixed and deterministic: it was drafted
from live market data observed at build time (7 Dec 2026, ~04:00 UTC)
and selected from a 20-candidate pool by an internal head-to-head
tournament judged on the competition's own rubric.

Anchor data (verified at build time):
- Spot BTC $47,174 (CoinGecko; Coinbase $47,157), +6.9% in 24h.
- 7-day range: high $61,243, low $41,334 (a 32% peak-to-trough flush).
- US spot ETF flows (Farside): about $5.0bn net outflows over 12
  sessions 18 Nov-4 Dec 2026, 11 of 12 days negative; only inflow day
  2 Dec (+$190.2m); worst days 3 Dec -$715.6m, 4 Dec -$535.7m.
- Post-halving issuance: 450 BTC/day (April 2024 halving).
"""

import os

ENTRY_TEXT = (
    "Bitcoin is $47,174 on 7 Dec after a textbook flush: $61,243 to "
    "$41,334 in seven days, a 32% wipeout that flushed weak hands, then "
    "a +6.9% snap-back in 24 hours. ETF "
    "outflows of about $5.0bn since 18 Nov explain the fall, not the "
    "future \u2014 flows lag, and the only inflow day (2 Dec, +$190m) came "
    "right before the bounce. With the flush done and issuance halved "
    "to 450 BTC a day, the recovery has room. Call: $53,000 on Christmas "
    "Day, range $45,000\u2013$58,000, confidence 58%. Wrong if: a daily "
    "close below the $41,334 low, or ETF outflows above $500m a day "
    "resume for a week."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 800, f"entry length {len(text)} out of range"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
