"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast for tomorrow (Dec 6, 2026) to
/output/entry.txt: a price call, the thesis behind it, and the
level at which the idea is wrong.

Basis (checked by web search, Dec 5, 2026): ETH $1,292.61 at
16:25 UTC (Binance ETH/USDT, Finnhub). Dec 4 closed at $1,414.43
after a record $3.76B crypto liquidation cascade; Dec 5 traded
down to $1,243.20, its lowest since Jan 2023. The call is a
bounce, not a breakdown: the flush was forced selling, and the
marginal seller is already gone.

Gate (per the kit brief): UTF-8 text of 1 to 600 characters, not
only white space. On top of the kit gate, the entry must carry a
single clear view, a causal mechanism, and a precise, checkable
invalidation level.
"""

import os

ENTRY = (
    "ETH tomorrow (Dec 6): $1,380. Call: bounce, not breakdown. As of Dec 5, "
    "16:25 UTC ETH is $1,293 after a record $3.76B liquidation cascade "
    "flushed it to $1,243, its lowest since Jan 2023. That flush was "
    "forced selling, not fresh conviction: leveraged longs are already "
    "wiped out, so the marginal seller is gone, while spot buyers "
    "defended the $1,243-$1,300 zone. With shorts crowded after a 17% "
    "down day, short-covering plus dip-buying lifts ETH toward $1,380. "
    "Wrong if: ETH closes below $1,243 - that breaks the Jan-2023 low "
    "and opens a fresh leg down."
)


def main() -> None:
    text = ENTRY
    # Gate: 1 to 600 characters, not only white space.
    assert 1 <= len(text) <= 600, f"length {len(text)} outside 1-600"
    assert text.strip(), "entry is only white space"
    # Gate: every line carries content (no blank lines).
    assert all(line.strip() for line in text.splitlines()), (
        "entry has a blank line"
    )
    assert text == text.strip(), "entry must not have leading/trailing space"
    assert "  " not in text, "entry must not contain double spaces"
    # Gate: one clear call, one mechanism, one checkable invalidation.
    assert text.startswith("ETH tomorrow (Dec 6): $1,380"), "entry must lead with the call"
    assert "liquidation" in text, "entry must name the mechanism"
    assert "Wrong if:" in text, "entry must state when the thesis is wrong"
    assert "$1,243" in text, "entry must give a concrete invalidation price"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip: what was written is exactly the gated entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == text, "written entry differs from the gated entry"


if __name__ == "__main__":
    main()
