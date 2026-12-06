#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt: a definite price plus one sentence of reasoning.

Grounding (researched 6 Dec 2026, ~00:45 UTC): Bitcoin traded near
$43,200 after falling from ~$59,000 on 3 Dec to a $41,666 low on
4 Dec — a $3.9B liquidation cascade. The call below says the flush
is spent but supply stays heavy, so price grinds back toward the low.
"""

import os

ENTRY = (
    "Bitcoin: $41,800 at 00:00 UTC on 8 December 2026. "
    "The NSA quantum warning set off $3.9B of liquidations, "
    "and with $1.25B of ETF outflows in two days plus Metaplanet "
    "moving 19,041 BTC to Coinbase Prime, supply stays heavy "
    "into the pre-Fed lull, grinding price to its $42,000 low."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
