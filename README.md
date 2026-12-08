# BTC Tomorrow: Sharpest Price Call Wins

[![GitHub repo size](https://img.shields.io/github/repo-size/arnesasarizky/btc-tomorrow-call-2026b)](https://github.com/arnesasarizky/btc-tomorrow-call-2026b)
[![GitHub last commit](https://img.shields.io/github/last-commit/arnesasarizky/btc-tomorrow-call-2026b)](https://github.com/arnesasarizky/btc-tomorrow-call-2026b/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![make.fun bounty](https://img.shields.io/badge/make.fun-BTC%20Tomorrow-blue)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A [make.fun](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) bounty entry: a small Python program that writes one sharp BTC price call for tomorrow to `/output/entry.txt` — one direction, one target, one named 24-hour catalyst, one concrete invalidation price.

## The call

Built from the fresh market read at 8 Dec 2026 ~00:00 UTC: BTC trading near **$47,800**, rebounding from the ~$40,800 crash low, with FOMC-week positioning driving the next leg. The program commits long toward **$50,000**, invalid below **$45,500**.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No network access is needed or used; the price levels are baked in at build time and only the date word is computed from the system clock, so a re-run on 9 Dec still names the correct tomorrow.
