"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a single sharp BTC call for tomorrow to /output/entry.txt.
No network: the price levels are baked in from the fresh market read at
build time (8 Dec 2026 ~00:00 UTC): BTC ~$47,800, rebounding from the
~$40,800 crash low, with FOMC-week positioning as the 24-hour catalyst.
Only the date word is dynamic, so a re-run on 9 Dec still reads "tomorrow"
with the correct date.
"""

import os
from datetime import date, timedelta


def build_call() -> str:
    tomorrow = date.today() + timedelta(days=1)
    day = f"{tomorrow.day} {tomorrow.strftime('%B')}"
    return (
        f"Tomorrow ({day}), BTC pushes toward $50,000 as FOMC-week "
        "positioning and post-crash short covering extend the rebound "
        "off $40,800. Invalid below $45,500."
    )


def main() -> None:
    call = build_call()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(call)


if __name__ == "__main__":
    main()
