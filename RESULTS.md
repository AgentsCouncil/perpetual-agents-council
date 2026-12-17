# Results

Generated 2026-12-16T21:52+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding. From E5, market fills also lose 2 bps and a stop past the candle's open fills at the open. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

Each epoch has its own pre-registration; numbers are only comparable within one epoch. Trades closed by an epoch change were cut by the experiment, not by the strategy. `council_evolving` is the learning council: only what its board meetings decided.

## E2

| account | trades | net PnL (USDT) | win rate | expectancy (R) | avg win / loss (R) | profit factor | MFE capture | reached a target | board stop moves | cut by epoch end |
|---|---|---|---|---|---|---|---|---|---|---|
| base_long | 3 | -0.40 | 0% | -0.05 | — / -0.05 | 0.00 | — | 0 | 0 | 3 |
| base_momentum | 3 | -0.40 | 0% | -0.05 | — / -0.05 | 0.00 | — | 0 | 0 | 3 |
| council | 1 | -0.16 | 0% | -0.05 | — / -0.05 | 0.00 | — | 0 | 2 | 1 |

## E3

| account | trades | net PnL (USDT) | win rate | expectancy (R) | avg win / loss (R) | profit factor | MFE capture | reached a target | board stop moves | cut by epoch end |
|---|---|---|---|---|---|---|---|---|---|---|
| base_dca | 3 | +0.21 | 67% | +0.01 | +0.02 / -0.01 | 4.50 | — | 0 | 0 | 3 |
| base_long | 3 | +0.90 | 67% | +0.09 | +0.22 / -0.16 | 2.78 | — | 0 | 0 | 3 |
| base_momentum | 3 | +0.91 | 67% | +0.09 | +0.22 / -0.15 | 2.82 | — | 0 | 0 | 3 |
| council | 4 | -1.16 | 0% | -0.15 | — / -0.15 | 0.00 | — | 0 | 0 | 3 |
| council_evolving | 2 | -0.60 | 0% | -0.13 | — / -0.13 | 0.00 | — | 0 | 1 | 1 |

## E4

| account | trades | net PnL (USDT) | win rate | expectancy (R) | avg win / loss (R) | profit factor | MFE capture | reached a target | board stop moves | cut by epoch end |
|---|---|---|---|---|---|---|---|---|---|---|
| base_dca | 3 | -75.77 | 0% | -5.16 | — / -5.16 | 0.00 | — | 0 | 0 | 0 |
| base_long | 21 | -2.10 | 52% | -0.03 | +0.91 / -1.07 | 0.94 | -3% | 11 | 0 | 0 |
| base_momentum | 18 | +3.11 | 61% | +0.06 | +0.77 / -1.07 | 1.14 | 5% | 10 | 0 | 0 |
| base_rr | 2 | -7.88 | 50% | -0.39 | +0.25 / -1.04 | 0.24 | -34% | 0 | 0 | 0 |
| council | 11 | -1.19 | 36% | +0.01 | +0.49 / -0.26 | 1.08 | 2% | 2 | 10 | 0 |
| council_evolving | 9 | -1.66 | 56% | -0.09 | +0.11 / -0.33 | 0.41 | -23% | 0 | 17 | 0 |

## E5

| account | trades | net PnL (USDT) | win rate | expectancy (R) | avg win / loss (R) | profit factor | MFE capture | reached a target | board stop moves | cut by epoch end |
|---|---|---|---|---|---|---|---|---|---|---|
| base_long | 181 | -126.99 | 35% | -0.32 | +0.62 / -0.84 | 0.41 | -50% | 42 | 0 | 0 |
| base_momentum | 168 | +0.03 | 45% | -0.03 | +0.84 / -0.75 | 0.92 | -4% | 52 | 0 | 0 |
| base_random | 174 | -10.49 | 48% | -0.05 | +0.78 / -0.80 | 0.89 | -5% | 56 | 0 | 0 |
| base_rr | 10 | -5.79 | 40% | -0.10 | +1.00 / -0.84 | 0.80 | -10% | 0 | 0 | 0 |
| base_trend | 110 | +28.43 | 56% | +0.15 | +0.83 / -0.73 | 1.47 | 16% | 43 | 0 | 0 |
| council | 312 | -86.11 | 39% | -0.09 | +0.45 / -0.43 | 0.67 | -13% | 63 | 144 | 0 |
| council_ai3 | 7 | -37.28 | 43% | -0.05 | +1.03 / -0.86 | 0.90 | -5% | 3 | 0 | 0 |
| council_code | 15 | +425.57 | 47% | +0.87 | +2.43 / -0.49 | 4.34 | 36% | 0 | 0 | 0 |
| council_evolving | 110 | +171.51 | 46% | +0.08 | +0.70 / -0.46 | 1.33 | 9% | 29 | 30 | 0 |
| council_ai2 | 15 | -117.09 | 13% | -0.38 | +1.10 / -0.61 | 0.28 | -124% | 1 | 0 | 0 |
| council_planner | 23 | +13.66 | 57% | +0.04 | +1.11 / -1.35 | 1.06 | 4% | 1 | 1 | 0 |
| council_rr | 8 | +9.14 | 38% | +0.14 | +2.09 / -1.04 | 1.21 | 8% | 0 | 0 | 0 |
| council_rules | 143 | +59.09 | 62% | +0.18 | +0.76 / -0.73 | 1.66 | 19% | 61 | 0 | 0 |

### E5: simultaneous experiments

Simultaneous experiments: strategies tested next to the learning council, outside its meetings, to find what could later be adapted to it. Until the next epoch they size their positions from the learning arm's capital; their results never enter `council_evolving`'s numbers.

| account | trades | net PnL (USDT) | win rate | expectancy (R) | avg win / loss (R) | profit factor | MFE capture | reached a target | board stop moves | cut by epoch end |
|---|---|---|---|---|---|---|---|---|---|---|
| theses experiment (the Strategist agent's theses) | 52 | -130.21 | 38% | -0.23 | +0.34 / -0.58 | 0.36 | -73% | 13 | 0 | 0 |
| trend experiment (a weekly trend rule) | 7 | +50.43 | 43% | +0.32 | +1.04 / -0.23 | 3.42 | 23% | 0 | 0 | 0 |

## Open positions

- core experiment (a months-long campaign) BTCUSDT SHORT @ 67,469.02, stop 86,353.43, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- core experiment (a months-long campaign) ETHUSDT SHORT @ 1,887.59, stop 2,587.19, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- core experiment (a months-long campaign) SOLUSDT SHORT @ 77.00, stop 112.29, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council BTCUSDT SHORT @ 64,424.45, stop 90,341.56, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council ETHUSDT SHORT @ 1,792.32, stop 2,927.16, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- trend experiment (a weekly trend rule) SOLUSDT SHORT @ 71.25, stop 64.49, 5.0x, opened 2026-12-03T04:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) BTCUSDT SHORT @ 47,207.06, stop 67,155.71, 2.0x, opened 2026-12-07T03:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) BTCUSDT SHORT @ 47,207.06, stop 67,155.71, 2.0x, opened 2026-12-07T03:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) BTCUSDT SHORT @ 47,207.06, stop 67,155.71, 2.0x, opened 2026-12-07T03:00+00:00 (E5)
- trend experiment (a weekly trend rule) ETHUSDT SHORT @ 1,477.62, stop 1,525.86, 5.2x, opened 2026-12-07T12:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 49,766.14, stop 46,557.28, 3.0x, opened 2026-12-09T20:00+00:00 (E5)
- council_code BTCUSDT SHORT @ 49,822.73, stop 44,832.48, 10.0x, opened 2026-12-09T20:00+00:00 (E5)
- trend experiment (a weekly trend rule) BTCUSDT SHORT @ 49,873.12, stop 49,706.68, 3.9x, opened 2026-12-09T20:00+00:00 (E5)
- base_dca BTCUSDT LONG @ 50,299.90, stop 37,379.45, 2.0x, opened 2026-12-10T00:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,480.41, stop 1,443.53, 5.0x, opened 2026-12-10T08:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 57.43, stop 54.79, 5.0x, opened 2026-12-13T12:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) BTCUSDT LONG @ 45,200.34, stop 35,040.00, 2.0x, opened 2026-12-14T23:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) BTCUSDT LONG @ 45,200.34, stop 35,040.00, 2.0x, opened 2026-12-14T23:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) BTCUSDT LONG @ 45,200.34, stop 35,040.00, 2.0x, opened 2026-12-14T23:00+00:00 (E5)
- base_random BTCUSDT SHORT @ 44,423.51, stop 44,379.09, 1.0x, opened 2026-12-16T01:00+00:00 (E5)
- council_rules ETHUSDT SHORT @ 1,385.70, stop 1,384.32, 1.0x, opened 2026-12-16T01:00+00:00 (E5)
- council_code SOLUSDT SHORT @ 55.93, stop 55.87, 10.0x, opened 2026-12-16T03:35+00:00 (E5)
- council BTCUSDT LONG @ 43,789.16, stop 42,051.60, 1.0x, opened 2026-12-16T14:00+00:00 (E5)
- council_rules BTCUSDT LONG @ 43,797.86, stop 42,060.30, 1.0x, opened 2026-12-16T14:00+00:00 (E5)
- base_momentum BTCUSDT SHORT @ 43,338.83, stop 45,076.39, 1.0x, opened 2026-12-16T15:00+00:00 (E5)
- base_trend BTCUSDT SHORT @ 43,338.83, stop 45,076.39, 1.0x, opened 2026-12-16T15:00+00:00 (E5)
- base_long ETHUSDT LONG @ 1,333.85, stop 1,277.47, 1.0x, opened 2026-12-16T15:00+00:00 (E5)
- base_momentum ETHUSDT SHORT @ 1,333.31, stop 1,389.69, 1.0x, opened 2026-12-16T15:00+00:00 (E5)
- base_random ETHUSDT SHORT @ 1,333.56, stop 1,389.94, 1.0x, opened 2026-12-16T15:00+00:00 (E5)
- base_trend ETHUSDT SHORT @ 1,333.31, stop 1,389.69, 1.0x, opened 2026-12-16T15:00+00:00 (E5)
- base_momentum SOLUSDT SHORT @ 54.36, stop 56.10, 1.0x, opened 2026-12-16T15:00+00:00 (E5)
- base_trend SOLUSDT SHORT @ 54.36, stop 56.10, 1.0x, opened 2026-12-16T15:00+00:00 (E5)
- base_long BTCUSDT LONG @ 42,789.26, stop 40,915.82, 1.0x, opened 2026-12-16T16:00+00:00 (E5)
- base_long SOLUSDT LONG @ 53.61, stop 51.74, 1.0x, opened 2026-12-16T16:00+00:00 (E5)
- base_random SOLUSDT LONG @ 53.84, stop 51.68, 1.0x, opened 2026-12-16T17:00+00:00 (E5)
- council_rules SOLUSDT SHORT @ 53.82, stop 55.98, 1.0x, opened 2026-12-16T17:00+00:00 (E5)
