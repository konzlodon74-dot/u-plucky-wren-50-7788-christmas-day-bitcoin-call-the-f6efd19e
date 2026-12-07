"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a single short Bitcoin outlook (under 800 characters) to
/output/entry.txt. The text is fully baked in as a constant: no network
calls, no file reads outside this repo.
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades near $47,200 on 7 Dec 2026, down from $59,700 on 2 Dec "
    "after crashing to $40,833 on 5 Dec, its lowest since Jan 2024. "
    "November fell 23%, the worst month since June 2022. US spot ETFs lost "
    "$5.24bn over 13 sessions to 4 Dec (Farside), including a record $6.2bn "
    "November outflow; only one inflow day, $190m on 2 Dec, broke the streak. "
    "Macro stays tight: a 25bp Fed hike on 9 Dec is ~90% priced and the "
    "10-year yields 5.08%. Offsetting this, post-halving issuance is only "
    "~450 BTC/day and the 14-day RSI hit 12.6, lowest "
    "since Nov 2018, and $5bn of losses were realized on 4 Dec, flushing "
    "leveraged longs. CALL: $52,000 on Christmas Day 2026, range "
    "$44,000-$58,000, confidence 40%. Wrong if ETF outflows resume above "
    "$300m/day or BTC closes below $40,000."
)


def main() -> None:
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 800, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
