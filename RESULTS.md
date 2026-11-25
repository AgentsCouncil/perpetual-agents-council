# Results

Generated 2026-11-25T19:39+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding. From E5, market fills also lose 2 bps and a stop past the candle's open fills at the open. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

Each epoch has its own pre-registration; numbers are only comparable within one epoch. Trades closed by an epoch change were cut by the experiment, not by the strategy.

## E2

| arm | trades | net PnL (USDT) | win rate | expectancy (R) | avg win / loss (R) | profit factor | MFE capture | reached a target | board stop moves | cut by epoch end |
|---|---|---|---|---|---|---|---|---|---|---|
| base_long | 3 | -0.40 | 0% | -0.05 | — / -0.05 | 0.00 | — | 0 | 0 | 3 |
| base_momentum | 3 | -0.40 | 0% | -0.05 | — / -0.05 | 0.00 | — | 0 | 0 | 3 |
| council | 1 | -0.16 | 0% | -0.05 | — / -0.05 | 0.00 | — | 0 | 2 | 1 |

## E3

| arm | trades | net PnL (USDT) | win rate | expectancy (R) | avg win / loss (R) | profit factor | MFE capture | reached a target | board stop moves | cut by epoch end |
|---|---|---|---|---|---|---|---|---|---|---|
| base_dca | 3 | +0.21 | 67% | +0.01 | +0.02 / -0.01 | 4.50 | — | 0 | 0 | 3 |
| base_long | 3 | +0.90 | 67% | +0.09 | +0.22 / -0.16 | 2.78 | — | 0 | 0 | 3 |
| base_momentum | 3 | +0.91 | 67% | +0.09 | +0.22 / -0.15 | 2.82 | — | 0 | 0 | 3 |
| council | 4 | -1.16 | 0% | -0.15 | — / -0.15 | 0.00 | — | 0 | 0 | 3 |
| council_evolving | 2 | -0.60 | 0% | -0.13 | — / -0.13 | 0.00 | — | 0 | 1 | 1 |

## E4

| arm | trades | net PnL (USDT) | win rate | expectancy (R) | avg win / loss (R) | profit factor | MFE capture | reached a target | board stop moves | cut by epoch end |
|---|---|---|---|---|---|---|---|---|---|---|
| base_long | 21 | -2.10 | 52% | -0.03 | +0.91 / -1.07 | 0.94 | -3% | 11 | 0 | 0 |
| base_momentum | 18 | +3.11 | 61% | +0.06 | +0.77 / -1.07 | 1.14 | 5% | 10 | 0 | 0 |
| base_rr | 2 | -7.88 | 50% | -0.39 | +0.25 / -1.04 | 0.24 | -34% | 0 | 0 | 0 |
| council | 11 | -1.19 | 36% | +0.01 | +0.49 / -0.26 | 1.08 | 2% | 2 | 10 | 0 |
| council_evolving | 9 | -1.66 | 56% | -0.09 | +0.11 / -0.33 | 0.41 | -23% | 0 | 17 | 0 |

## E5

| arm | trades | net PnL (USDT) | win rate | expectancy (R) | avg win / loss (R) | profit factor | MFE capture | reached a target | board stop moves | cut by epoch end |
|---|---|---|---|---|---|---|---|---|---|---|
| base_long | 98 | -92.65 | 31% | -0.40 | +0.61 / -0.85 | 0.32 | -71% | 21 | 0 | 0 |
| base_momentum | 85 | +15.94 | 47% | +0.04 | +0.89 / -0.71 | 1.10 | 4% | 33 | 0 | 0 |
| base_random | 92 | -6.96 | 47% | -0.06 | +0.78 / -0.80 | 0.85 | -7% | 29 | 0 | 0 |
| base_rr | 8 | -42.49 | 25% | -0.61 | +0.08 / -0.84 | 0.03 | -99% | 0 | 0 | 0 |
| base_trend | 35 | +14.19 | 63% | +0.25 | +0.79 / -0.67 | 2.00 | 23% | 18 | 0 | 0 |
| council | 169 | -67.36 | 35% | -0.12 | +0.45 / -0.43 | 0.56 | -18% | 30 | 72 | 0 |
| council_ai3 | 2 | +26.13 | 100% | +1.31 | +1.31 / — | — | 74% | 2 | 0 | 0 |
| council_evolving | 110 | +64.03 | 43% | +0.02 | +0.57 / -0.39 | 1.11 | 3% | 31 | 27 | 0 |
| council_ai2 | 9 | -29.04 | 11% | -0.21 | +2.05 / -0.49 | 0.52 | -65% | 1 | 0 | 0 |
| council_planner | 3 | -0.39 | 33% | -0.01 | +2.05 / -1.03 | 0.99 | -1% | 1 | 0 | 0 |
| council_rr | 4 | -40.97 | 0% | -1.04 | — / -1.04 | 0.00 | -395% | 0 | 0 | 0 |
| council_rules | 76 | +31.60 | 61% | +0.17 | +0.78 / -0.75 | 1.59 | 17% | 33 | 0 | 0 |

## Open positions

- base_dca BTCUSDT LONG @ 70,732.79, stop 54,888.77, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca ETHUSDT LONG @ 2,022.19, stop 1,386.54, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca SOLUSDT LONG @ 81.44, stop 54.03, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- council_evolving BTCUSDT SHORT @ 71,729.06, stop 86,353.43, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,940.40, stop 2,587.19, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 78.31, stop 112.29, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council BTCUSDT SHORT @ 70,226.35, stop 90,341.56, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council ETHUSDT SHORT @ 1,950.21, stop 2,927.16, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 63,510.70, stop 78,598.00, 2.0x, opened 2026-11-23T14:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 63,510.70, stop 78,598.00, 2.0x, opened 2026-11-23T14:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 63,510.70, stop 78,598.00, 2.0x, opened 2026-11-23T14:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 62,882.62, stop 65,117.30, 5.0x, opened 2026-11-23T16:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,732.39, stop 1,872.03, 5.0x, opened 2026-11-23T20:00+00:00 (E5)
- base_rr ETHUSDT SHORT @ 1,706.13, stop 1,704.42, 2.8x, opened 2026-11-24T00:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 61,244.35, stop 52,608.00, 2.0x, opened 2026-11-24T00:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 70.91, stop 55.20, 2.0x, opened 2026-11-24T03:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 60,502.90, stop 60,442.39, 10.0x, opened 2026-11-24T06:00+00:00 (E5)
- council_ai3 BTCUSDT SHORT @ 60,389.82, stop 60,329.43, 10.0x, opened 2026-11-24T06:00+00:00 (E5)
- council_rr BTCUSDT SHORT @ 60,389.82, stop 62,712.02, 2.6x, opened 2026-11-24T06:00+00:00 (E5)
- base_rr BTCUSDT SHORT @ 60,389.92, stop 62,712.02, 2.6x, opened 2026-11-24T06:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 59,991.80, stop 52,608.00, 2.0x, opened 2026-11-24T10:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 70.85, stop 77.01, 5.0x, opened 2026-11-24T12:00+00:00 (E5)
- base_momentum ETHUSDT SHORT @ 1,659.73, stop 1,712.34, 1.0x, opened 2026-11-25T04:00+00:00 (E5)
- council_rules ETHUSDT LONG @ 1,642.37, stop 1,580.02, 1.0x, opened 2026-11-25T08:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,639.55, stop 1,286.40, 2.0x, opened 2026-11-25T08:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,639.55, stop 1,286.40, 2.0x, opened 2026-11-25T08:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,639.55, stop 1,286.40, 2.0x, opened 2026-11-25T08:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,639.55, stop 1,286.40, 2.0x, opened 2026-11-25T08:00+00:00 (E5)
- base_random BTCUSDT LONG @ 58,498.50, stop 56,657.02, 1.0x, opened 2026-11-25T12:00+00:00 (E5)
- base_long BTCUSDT LONG @ 58,081.41, stop 58,139.50, 1.0x, opened 2026-11-25T14:00+00:00 (E5)
- base_long SOLUSDT LONG @ 66.71, stop 66.78, 1.0x, opened 2026-11-25T14:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 58,037.61, stop 52,608.00, 2.0x, opened 2026-11-25T14:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 66.76, stop 55.20, 2.0x, opened 2026-11-25T14:00+00:00 (E5)
- council_rules BTCUSDT SHORT @ 58,469.20, stop 60,310.68, 1.0x, opened 2026-11-25T15:00+00:00 (E5)
- base_long ETHUSDT LONG @ 1,660.82, stop 1,609.95, 1.0x, opened 2026-11-25T15:00+00:00 (E5)
- council_planner ETHUSDT SHORT @ 1,680.80, stop 1,706.00, 10.0x, opened 2026-11-25T15:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,663.17, stop 1,721.87, 10.0x, opened 2026-11-25T15:00+00:00 (E5)
- council_ai3 ETHUSDT SHORT @ 1,663.17, stop 1,725.45, 10.0x, opened 2026-11-25T15:00+00:00 (E5)
- base_random ETHUSDT LONG @ 1,646.33, stop 1,647.98, 1.0x, opened 2026-11-25T16:00+00:00 (E5)
- council_ai2 SOLUSDT SHORT @ 68.67, stop 71.74, 10.0x, opened 2026-11-25T17:05+00:00 (E5)
- base_momentum BTCUSDT SHORT @ 59,617.37, stop 61,293.50, 1.0x, opened 2026-11-25T18:00+00:00 (E5)
- base_trend BTCUSDT SHORT @ 59,634.67, stop 61,310.80, 1.0x, opened 2026-11-25T18:00+00:00 (E5)
- base_trend ETHUSDT SHORT @ 1,677.89, stop 1,733.02, 1.0x, opened 2026-11-25T18:00+00:00 (E5)
- base_momentum SOLUSDT LONG @ 69.44, stop 65.34, 1.0x, opened 2026-11-25T18:00+00:00 (E5)
- council_rules SOLUSDT SHORT @ 69.44, stop 72.20, 1.0x, opened 2026-11-25T18:00+00:00 (E5)
- council BTCUSDT SHORT @ 59,587.98, stop 61,264.11, 1.0x, opened 2026-11-25T18:40+00:00 (E5)
- base_random SOLUSDT SHORT @ 69.96, stop 72.72, 1.0x, opened 2026-11-25T19:00+00:00 (E5)
- base_trend SOLUSDT SHORT @ 69.97, stop 72.73, 1.0x, opened 2026-11-25T19:00+00:00 (E5)
