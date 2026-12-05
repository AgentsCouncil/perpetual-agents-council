# Results

Generated 2026-12-05T02:05+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding. From E5, market fills also lose 2 bps and a stop past the candle's open fills at the open. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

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
| base_dca | 3 | -75.77 | 0% | -5.16 | — / -5.16 | 0.00 | — | 0 | 0 | 0 |
| base_long | 21 | -2.10 | 52% | -0.03 | +0.91 / -1.07 | 0.94 | -3% | 11 | 0 | 0 |
| base_momentum | 18 | +3.11 | 61% | +0.06 | +0.77 / -1.07 | 1.14 | 5% | 10 | 0 | 0 |
| base_rr | 2 | -7.88 | 50% | -0.39 | +0.25 / -1.04 | 0.24 | -34% | 0 | 0 | 0 |
| council | 11 | -1.19 | 36% | +0.01 | +0.49 / -0.26 | 1.08 | 2% | 2 | 10 | 0 |
| council_evolving | 9 | -1.66 | 56% | -0.09 | +0.11 / -0.33 | 0.41 | -23% | 0 | 17 | 0 |

## E5

| arm | trades | net PnL (USDT) | win rate | expectancy (R) | avg win / loss (R) | profit factor | MFE capture | reached a target | board stop moves | cut by epoch end |
|---|---|---|---|---|---|---|---|---|---|---|
| base_long | 138 | -105.34 | 34% | -0.34 | +0.66 / -0.86 | 0.40 | -53% | 34 | 0 | 0 |
| base_momentum | 129 | +1.47 | 44% | -0.04 | +0.89 / -0.77 | 0.91 | -4% | 44 | 0 | 0 |
| base_random | 133 | -8.30 | 48% | -0.05 | +0.79 / -0.83 | 0.88 | -6% | 44 | 0 | 0 |
| base_rr | 10 | -5.79 | 40% | -0.10 | +1.00 / -0.84 | 0.80 | -10% | 0 | 0 | 0 |
| base_trend | 69 | +23.82 | 59% | +0.19 | +0.86 / -0.78 | 1.61 | 19% | 31 | 0 | 0 |
| council | 223 | -59.25 | 39% | -0.08 | +0.47 / -0.43 | 0.69 | -11% | 46 | 96 | 0 |
| council_ai3 | 7 | -37.28 | 43% | -0.05 | +1.03 / -0.86 | 0.90 | -5% | 3 | 0 | 0 |
| council_code | 8 | +218.24 | 38% | +0.98 | +3.29 / -0.40 | 4.93 | 34% | 0 | 0 | 0 |
| council_evolving | 145 | +53.46 | 46% | +0.01 | +0.59 / -0.49 | 1.04 | 1% | 42 | 27 | 0 |
| council_ai2 | 15 | -117.09 | 13% | -0.38 | +1.10 / -0.61 | 0.28 | -124% | 1 | 0 | 0 |
| council_planner | 15 | +9.05 | 47% | +0.01 | +1.82 / -1.58 | 1.01 | 1% | 1 | 1 | 0 |
| council_rr | 8 | +9.14 | 38% | +0.14 | +2.09 / -1.04 | 1.21 | 8% | 0 | 0 | 0 |
| council_rules | 111 | +47.05 | 62% | +0.18 | +0.76 / -0.77 | 1.62 | 18% | 48 | 0 | 0 |

## Open positions

- council_evolving BTCUSDT SHORT @ 67,469.02, stop 86,353.43, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,887.59, stop 2,587.19, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 77.00, stop 112.29, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council BTCUSDT SHORT @ 67,801.63, stop 90,341.56, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council ETHUSDT SHORT @ 1,877.25, stop 2,927.16, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 62,882.62, stop 52,417.01, 5.0x, opened 2026-11-23T16:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,732.39, stop 1,751.99, 5.0x, opened 2026-11-23T20:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 71.25, stop 74.93, 5.0x, opened 2026-12-03T04:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,579.28, stop 1,286.40, 2.0x, opened 2026-12-03T06:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,579.28, stop 1,286.40, 2.0x, opened 2026-12-03T06:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,579.28, stop 1,286.40, 2.0x, opened 2026-12-03T06:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,579.28, stop 1,286.40, 2.0x, opened 2026-12-03T06:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,613.69, stop 1,612.07, 10.0x, opened 2026-12-03T17:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 69.67, stop 63.99, 10.0x, opened 2026-12-03T21:20+00:00 (E5)
- base_momentum BTCUSDT SHORT @ 50,530.29, stop 50,479.76, 1.0x, opened 2026-12-04T10:00+00:00 (E5)
- base_random BTCUSDT SHORT @ 50,530.29, stop 50,479.76, 1.0x, opened 2026-12-04T10:00+00:00 (E5)
- base_trend BTCUSDT SHORT @ 50,521.89, stop 50,471.37, 1.0x, opened 2026-12-04T10:00+00:00 (E5)
- council_code ETHUSDT SHORT @ 1,567.93, stop 1,466.85, 10.0x, opened 2026-12-04T11:00+00:00 (E5)
- council_rules SOLUSDT SHORT @ 61.64, stop 61.58, 1.0x, opened 2026-12-04T20:00+00:00 (E5)
- base_long BTCUSDT LONG @ 45,952.89, stop 41,097.29, 1.0x, opened 2026-12-04T23:00+00:00 (E5)
- council_rules BTCUSDT SHORT @ 45,934.51, stop 50,790.11, 1.0x, opened 2026-12-04T23:00+00:00 (E5)
- base_long ETHUSDT LONG @ 1,405.46, stop 1,284.50, 1.0x, opened 2026-12-04T23:00+00:00 (E5)
- base_momentum ETHUSDT SHORT @ 1,404.90, stop 1,525.86, 1.0x, opened 2026-12-04T23:00+00:00 (E5)
- base_random ETHUSDT LONG @ 1,405.70, stop 1,284.74, 1.0x, opened 2026-12-04T23:00+00:00 (E5)
- council_rules ETHUSDT SHORT @ 1,405.14, stop 1,526.10, 1.0x, opened 2026-12-04T23:00+00:00 (E5)
- base_trend ETHUSDT SHORT @ 1,405.14, stop 1,526.10, 1.0x, opened 2026-12-04T23:00+00:00 (E5)
- base_long SOLUSDT LONG @ 57.02, stop 51.29, 1.0x, opened 2026-12-04T23:00+00:00 (E5)
- base_momentum SOLUSDT SHORT @ 57.01, stop 62.74, 1.0x, opened 2026-12-04T23:00+00:00 (E5)
- base_random SOLUSDT SHORT @ 57.00, stop 62.73, 1.0x, opened 2026-12-04T23:00+00:00 (E5)
- base_trend SOLUSDT SHORT @ 57.02, stop 62.75, 1.0x, opened 2026-12-04T23:00+00:00 (E5)
- council SOLUSDT SHORT @ 57.05, stop 64.16, 1.0x, opened 2026-12-05T00:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 45,465.39, stop 36,480.00, 2.0x, opened 2026-12-05T00:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 45,465.39, stop 36,480.00, 2.0x, opened 2026-12-05T00:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 45,465.39, stop 36,480.00, 2.0x, opened 2026-12-05T00:00+00:00 (E5)
