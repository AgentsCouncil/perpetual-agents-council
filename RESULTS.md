# Results

Generated 2026-12-06T18:59+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding. From E5, market fills also lose 2 bps and a stop past the candle's open fills at the open. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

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
| base_long | 143 | -106.12 | 34% | -0.33 | +0.66 / -0.85 | 0.41 | -53% | 35 | 0 | 0 |
| base_momentum | 133 | +4.10 | 45% | -0.02 | +0.88 / -0.77 | 0.95 | -2% | 46 | 0 | 0 |
| base_random | 138 | -6.79 | 49% | -0.04 | +0.79 / -0.82 | 0.90 | -5% | 46 | 0 | 0 |
| base_rr | 10 | -5.79 | 40% | -0.10 | +1.00 / -0.84 | 0.80 | -10% | 0 | 0 | 0 |
| base_trend | 74 | +23.86 | 59% | +0.20 | +0.85 / -0.77 | 1.63 | 19% | 33 | 0 | 0 |
| council | 236 | -62.77 | 39% | -0.08 | +0.47 / -0.43 | 0.68 | -12% | 48 | 111 | 0 |
| council_ai3 | 7 | -37.28 | 43% | -0.05 | +1.03 / -0.86 | 0.90 | -5% | 3 | 0 | 0 |
| council_code | 9 | +308.71 | 44% | +1.15 | +3.09 / -0.40 | 6.17 | 37% | 0 | 0 | 0 |
| council_evolving | 152 | +34.07 | 44% | -0.02 | +0.59 / -0.50 | 0.92 | -3% | 42 | 27 | 0 |
| council_ai2 | 15 | -117.09 | 13% | -0.38 | +1.10 / -0.61 | 0.28 | -124% | 1 | 0 | 0 |
| council_planner | 15 | +9.05 | 47% | +0.01 | +1.82 / -1.58 | 1.01 | 1% | 1 | 1 | 0 |
| council_rr | 8 | +9.14 | 38% | +0.14 | +2.09 / -1.04 | 1.21 | 8% | 0 | 0 | 0 |
| council_rules | 115 | +49.51 | 63% | +0.19 | +0.77 / -0.78 | 1.65 | 19% | 51 | 0 | 0 |

## Open positions

- council_evolving BTCUSDT SHORT @ 67,469.02, stop 86,353.43, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,887.59, stop 2,587.19, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 77.00, stop 112.29, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council BTCUSDT SHORT @ 64,424.45, stop 90,341.56, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council ETHUSDT SHORT @ 1,877.25, stop 2,927.16, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 62,882.62, stop 50,187.51, 5.0x, opened 2026-11-23T16:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,732.39, stop 1,511.42, 5.0x, opened 2026-11-23T20:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 71.25, stop 64.73, 5.0x, opened 2026-12-03T04:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,613.69, stop 1,466.00, 3.0x, opened 2026-12-03T17:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 69.67, stop 63.07, 3.0x, opened 2026-12-03T21:20+00:00 (E5)
- base_momentum ETHUSDT SHORT @ 1,336.34, stop 1,491.26, 1.0x, opened 2026-12-06T00:00+00:00 (E5)
- base_trend ETHUSDT SHORT @ 1,336.40, stop 1,491.32, 1.0x, opened 2026-12-06T00:00+00:00 (E5)
- base_long SOLUSDT LONG @ 56.85, stop 51.06, 1.0x, opened 2026-12-06T00:00+00:00 (E5)
- base_momentum SOLUSDT LONG @ 56.85, stop 51.06, 1.0x, opened 2026-12-06T00:00+00:00 (E5)
- base_random SOLUSDT LONG @ 56.86, stop 51.06, 1.0x, opened 2026-12-06T00:00+00:00 (E5)
- council_rules BTCUSDT SHORT @ 43,194.46, stop 47,609.21, 1.0x, opened 2026-12-06T01:00+00:00 (E5)
- council_rules ETHUSDT SHORT @ 1,392.56, stop 1,502.75, 1.0x, opened 2026-12-06T09:00+00:00 (E5)
- base_momentum BTCUSDT LONG @ 45,023.90, stop 40,272.99, 1.0x, opened 2026-12-06T11:00+00:00 (E5)
- base_random BTCUSDT SHORT @ 45,007.20, stop 48,938.00, 1.0x, opened 2026-12-06T11:00+00:00 (E5)
- base_trend BTCUSDT SHORT @ 45,007.20, stop 48,938.00, 1.0x, opened 2026-12-06T11:00+00:00 (E5)
- council_planner SOLUSDT SHORT @ 61.31, stop 64.04, 10.0x, opened 2026-12-06T12:30+00:00 (E5)
- council_code ETHUSDT SHORT @ 1,428.31, stop 1,546.49, 10.0x, opened 2026-12-06T12:30+00:00 (E5)
- council_code SOLUSDT SHORT @ 61.31, stop 66.47, 10.0x, opened 2026-12-06T12:30+00:00 (E5)
- base_long ETHUSDT LONG @ 1,429.96, stop 1,320.67, 1.0x, opened 2026-12-06T13:00+00:00 (E5)
- base_random ETHUSDT LONG @ 1,429.88, stop 1,320.59, 1.0x, opened 2026-12-06T13:00+00:00 (E5)
- base_trend SOLUSDT SHORT @ 61.33, stop 67.82, 1.0x, opened 2026-12-06T13:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,434.37, stop 1,814.03, 2.0x, opened 2026-12-06T13:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,434.37, stop 1,814.03, 2.0x, opened 2026-12-06T13:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,434.37, stop 1,814.03, 2.0x, opened 2026-12-06T13:00+00:00 (E5)
- base_long BTCUSDT LONG @ 45,863.77, stop 40,275.23, 1.0x, opened 2026-12-06T14:00+00:00 (E5)
