# Results

Generated 2026-12-01T02:02+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding. From E5, market fills also lose 2 bps and a stop past the candle's open fills at the open. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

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
| base_long | 117 | -88.35 | 36% | -0.32 | +0.62 / -0.85 | 0.41 | -52% | 29 | 0 | 0 |
| base_momentum | 110 | -15.56 | 40% | -0.12 | +0.84 / -0.76 | 0.74 | -14% | 34 | 0 | 0 |
| base_random | 114 | -13.44 | 46% | -0.08 | +0.75 / -0.81 | 0.81 | -10% | 36 | 0 | 0 |
| base_rr | 9 | -42.48 | 33% | -0.54 | +0.05 / -0.84 | 0.03 | -75% | 0 | 0 | 0 |
| base_trend | 51 | +6.16 | 55% | +0.09 | +0.77 / -0.73 | 1.29 | 10% | 22 | 0 | 0 |
| council | 201 | -75.00 | 36% | -0.12 | +0.41 / -0.42 | 0.56 | -17% | 37 | 80 | 0 |
| council_ai3 | 7 | -37.28 | 43% | -0.05 | +1.03 / -0.86 | 0.90 | -5% | 3 | 0 | 0 |
| council_code | 2 | -16.12 | 0% | -0.27 | — / -0.27 | 0.00 | -19% | 0 | 0 | 0 |
| council_evolving | 119 | +41.17 | 45% | +0.01 | +0.53 / -0.40 | 1.06 | 2% | 36 | 27 | 0 |
| council_ai2 | 15 | -117.09 | 13% | -0.38 | +1.10 / -0.61 | 0.28 | -124% | 1 | 0 | 0 |
| council_planner | 11 | +17.14 | 55% | +0.18 | +2.11 / -2.14 | 1.18 | 15% | 1 | 1 | 0 |
| council_rr | 5 | -50.96 | 0% | -1.04 | — / -1.04 | 0.00 | -361% | 0 | 0 | 0 |
| council_rules | 95 | +27.83 | 60% | +0.12 | +0.72 / -0.77 | 1.40 | 13% | 41 | 0 | 0 |

## Open positions

- base_dca BTCUSDT LONG @ 70,732.79, stop 54,888.77, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca ETHUSDT LONG @ 2,022.19, stop 1,386.54, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca SOLUSDT LONG @ 78.42, stop 54.03, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- council_evolving BTCUSDT SHORT @ 69,236.70, stop 86,353.43, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,887.59, stop 2,587.19, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 77.00, stop 112.29, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council BTCUSDT SHORT @ 67,801.63, stop 90,341.56, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council ETHUSDT SHORT @ 1,877.25, stop 2,927.16, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 63,510.70, stop 78,598.00, 2.0x, opened 2026-11-23T14:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 63,510.70, stop 78,598.00, 2.0x, opened 2026-11-23T14:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 63,510.70, stop 78,598.00, 2.0x, opened 2026-11-23T14:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 62,882.62, stop 62,965.19, 5.0x, opened 2026-11-23T16:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,732.39, stop 1,779.82, 5.0x, opened 2026-11-23T20:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 61,244.35, stop 52,608.00, 2.0x, opened 2026-11-24T00:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 70.91, stop 55.20, 2.0x, opened 2026-11-24T03:00+00:00 (E5)
- council_rr BTCUSDT SHORT @ 60,389.82, stop 62,712.02, 2.6x, opened 2026-11-24T06:00+00:00 (E5)
- base_rr BTCUSDT SHORT @ 60,389.92, stop 62,712.02, 2.6x, opened 2026-11-24T06:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 59,991.80, stop 52,608.00, 2.0x, opened 2026-11-24T10:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 58,037.61, stop 52,608.00, 2.0x, opened 2026-11-25T14:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 66.76, stop 55.20, 2.0x, opened 2026-11-25T14:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 71.16, stop 74.58, 10.0x, opened 2026-11-26T04:00+00:00 (E5)
- council_planner SOLUSDT SHORT @ 73.90, stop 73.66, 5.0x, opened 2026-11-27T09:35+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,725.53, stop 1,695.35, 5.0x, opened 2026-11-27T10:00+00:00 (E5)
- council_rr ETHUSDT SHORT @ 1,722.08, stop 1,708.85, 4.3x, opened 2026-11-27T12:00+00:00 (E5)
- council_rr SOLUSDT SHORT @ 72.04, stop 74.23, 3.3x, opened 2026-11-27T17:00+00:00 (E5)
- council_code SOLUSDT SHORT @ 72.00, stop 74.57, 10.0x, opened 2026-11-27T18:00+00:00 (E5)
- council_code ETHUSDT SHORT @ 1,660.28, stop 1,713.15, 10.0x, opened 2026-11-27T22:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,645.85, stop 1,824.93, 2.0x, opened 2026-11-29T00:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 70.39, stop 74.98, 5.0x, opened 2026-11-29T12:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 60,459.41, stop 60,398.95, 10.0x, opened 2026-11-29T20:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,658.95, stop 1,824.93, 2.0x, opened 2026-11-30T01:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,658.95, stop 1,824.93, 2.0x, opened 2026-11-30T01:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 71.38, stop 55.20, 2.0x, opened 2026-11-30T01:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 71.38, stop 55.20, 2.0x, opened 2026-11-30T01:00+00:00 (E5)
- council_code BTCUSDT SHORT @ 59,877.72, stop 59,817.84, 10.0x, opened 2026-11-30T02:00+00:00 (E5)
- base_trend SOLUSDT SHORT @ 70.88, stop 73.11, 1.0x, opened 2026-11-30T12:00+00:00 (E5)
- base_long ETHUSDT LONG @ 1,638.32, stop 1,596.19, 1.0x, opened 2026-11-30T15:00+00:00 (E5)
- base_momentum ETHUSDT SHORT @ 1,641.22, stop 1,697.37, 1.0x, opened 2026-11-30T18:00+00:00 (E5)
- base_long BTCUSDT LONG @ 58,156.93, stop 58,215.09, 1.0x, opened 2026-11-30T20:00+00:00 (E5)
- base_random ETHUSDT SHORT @ 1,647.24, stop 1,697.54, 1.0x, opened 2026-11-30T22:00+00:00 (E5)
- base_long SOLUSDT LONG @ 71.48, stop 68.77, 1.0x, opened 2026-11-30T22:00+00:00 (E5)
- base_momentum SOLUSDT LONG @ 71.48, stop 68.77, 1.0x, opened 2026-11-30T22:00+00:00 (E5)
- base_momentum BTCUSDT SHORT @ 59,306.44, stop 61,176.23, 1.0x, opened 2026-11-30T23:00+00:00 (E5)
- base_random BTCUSDT SHORT @ 59,306.44, stop 61,176.23, 1.0x, opened 2026-11-30T23:00+00:00 (E5)
- base_trend BTCUSDT SHORT @ 59,306.44, stop 61,176.23, 1.0x, opened 2026-11-30T23:00+00:00 (E5)
- council_rules ETHUSDT SHORT @ 1,660.68, stop 1,698.06, 1.0x, opened 2026-12-01T00:00+00:00 (E5)
- base_trend ETHUSDT SHORT @ 1,660.95, stop 1,698.06, 1.0x, opened 2026-12-01T00:00+00:00 (E5)
- base_random SOLUSDT LONG @ 72.40, stop 70.53, 1.0x, opened 2026-12-01T00:00+00:00 (E5)
- council_rules SOLUSDT SHORT @ 72.40, stop 74.27, 1.0x, opened 2026-12-01T00:00+00:00 (E5)
