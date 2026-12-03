# Results

Generated 2026-12-03T09:43+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding. From E5, market fills also lose 2 bps and a stop past the candle's open fills at the open. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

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
| base_long | 129 | -94.64 | 35% | -0.32 | +0.66 / -0.84 | 0.42 | -51% | 32 | 0 | 0 |
| base_momentum | 120 | -11.36 | 42% | -0.09 | +0.85 / -0.77 | 0.79 | -11% | 38 | 0 | 0 |
| base_random | 124 | -13.92 | 48% | -0.08 | +0.74 / -0.82 | 0.82 | -9% | 39 | 0 | 0 |
| base_rr | 9 | -42.48 | 33% | -0.54 | +0.05 / -0.84 | 0.03 | -75% | 0 | 0 | 0 |
| base_trend | 60 | +10.70 | 57% | +0.12 | +0.79 / -0.76 | 1.36 | 12% | 25 | 0 | 0 |
| council | 209 | -70.32 | 37% | -0.10 | +0.42 / -0.41 | 0.60 | -15% | 40 | 87 | 0 |
| council_ai3 | 7 | -37.28 | 43% | -0.05 | +1.03 / -0.86 | 0.90 | -5% | 3 | 0 | 0 |
| council_code | 5 | -59.96 | 0% | -0.40 | — / -0.40 | 0.00 | -30% | 0 | 0 | 0 |
| council_evolving | 125 | +46.80 | 46% | +0.02 | +0.50 / -0.40 | 1.08 | 2% | 36 | 27 | 0 |
| council_ai2 | 15 | -117.09 | 13% | -0.38 | +1.10 / -0.61 | 0.28 | -124% | 1 | 0 | 0 |
| council_planner | 12 | +17.68 | 58% | +0.17 | +1.82 / -2.14 | 1.19 | 14% | 1 | 1 | 0 |
| council_rr | 6 | -48.04 | 17% | -0.82 | +0.31 / -1.04 | 0.06 | -110% | 0 | 0 | 0 |
| council_rules | 103 | +33.46 | 61% | +0.14 | +0.71 / -0.76 | 1.47 | 15% | 42 | 0 | 0 |

## Open positions

- base_dca BTCUSDT LONG @ 70,732.79, stop 54,888.77, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca ETHUSDT LONG @ 2,022.19, stop 1,386.54, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca SOLUSDT LONG @ 78.42, stop 54.03, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- council_evolving BTCUSDT SHORT @ 67,469.02, stop 86,353.43, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,887.59, stop 2,587.19, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 77.00, stop 112.29, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council BTCUSDT SHORT @ 67,801.63, stop 90,341.56, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council ETHUSDT SHORT @ 1,877.25, stop 2,927.16, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 63,510.70, stop 63,447.18, 2.0x, opened 2026-11-23T14:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 63,510.70, stop 63,447.18, 2.0x, opened 2026-11-23T14:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 63,510.70, stop 63,447.18, 2.0x, opened 2026-11-23T14:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 62,882.62, stop 62,965.19, 5.0x, opened 2026-11-23T16:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,732.39, stop 1,778.85, 5.0x, opened 2026-11-23T20:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 61,244.35, stop 52,608.00, 2.0x, opened 2026-11-24T00:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 70.91, stop 55.20, 2.0x, opened 2026-11-24T03:00+00:00 (E5)
- council_rr BTCUSDT SHORT @ 60,389.82, stop 59,455.64, 2.6x, opened 2026-11-24T06:00+00:00 (E5)
- base_rr BTCUSDT SHORT @ 60,389.92, stop 59,455.64, 2.6x, opened 2026-11-24T06:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 59,991.80, stop 52,608.00, 2.0x, opened 2026-11-24T10:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 58,037.61, stop 52,608.00, 2.0x, opened 2026-11-25T14:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 66.76, stop 55.20, 2.0x, opened 2026-11-25T14:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 71.16, stop 69.69, 5.0x, opened 2026-11-26T04:00+00:00 (E5)
- council_rr SOLUSDT SHORT @ 72.04, stop 71.13, 3.3x, opened 2026-11-27T17:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,645.85, stop 1,824.93, 2.0x, opened 2026-11-29T00:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,658.95, stop 1,824.93, 2.0x, opened 2026-11-30T01:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,658.95, stop 1,824.93, 2.0x, opened 2026-11-30T01:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 71.38, stop 55.20, 2.0x, opened 2026-11-30T01:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 71.38, stop 55.20, 2.0x, opened 2026-11-30T01:00+00:00 (E5)
- council_code ETHUSDT SHORT @ 1,696.62, stop 1,677.71, 10.0x, opened 2026-12-01T06:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 60,985.00, stop 58,309.50, 10.0x, opened 2026-12-01T08:55+00:00 (E5)
- council_code BTCUSDT SHORT @ 60,985.00, stop 58,309.50, 10.0x, opened 2026-12-01T08:55+00:00 (E5)
- council_code SOLUSDT SHORT @ 73.44, stop 70.61, 10.0x, opened 2026-12-01T10:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,664.11, stop 1,662.44, 10.0x, opened 2026-12-02T03:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 71.25, stop 74.93, 5.0x, opened 2026-12-03T04:00+00:00 (E5)
- base_long ETHUSDT LONG @ 1,588.82, stop 1,545.79, 1.0x, opened 2026-12-03T06:00+00:00 (E5)
- base_long SOLUSDT LONG @ 67.92, stop 66.01, 1.0x, opened 2026-12-03T06:00+00:00 (E5)
- base_random SOLUSDT LONG @ 67.91, stop 66.00, 1.0x, opened 2026-12-03T06:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,579.28, stop 1,286.40, 2.0x, opened 2026-12-03T06:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,579.28, stop 1,286.40, 2.0x, opened 2026-12-03T06:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,579.28, stop 1,286.40, 2.0x, opened 2026-12-03T06:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,579.28, stop 1,286.40, 2.0x, opened 2026-12-03T06:00+00:00 (E5)
- base_momentum BTCUSDT SHORT @ 56,888.52, stop 56,831.63, 1.0x, opened 2026-12-03T07:00+00:00 (E5)
- base_random BTCUSDT SHORT @ 56,881.12, stop 56,824.24, 1.0x, opened 2026-12-03T07:00+00:00 (E5)
- base_trend BTCUSDT SHORT @ 56,881.12, stop 56,824.24, 1.0x, opened 2026-12-03T07:00+00:00 (E5)
- base_momentum ETHUSDT SHORT @ 1,595.43, stop 1,638.46, 1.0x, opened 2026-12-03T07:00+00:00 (E5)
- base_random ETHUSDT SHORT @ 1,595.43, stop 1,638.46, 1.0x, opened 2026-12-03T07:00+00:00 (E5)
- council_rules ETHUSDT SHORT @ 1,595.67, stop 1,594.08, 1.0x, opened 2026-12-03T07:00+00:00 (E5)
- base_trend ETHUSDT SHORT @ 1,595.67, stop 1,594.08, 1.0x, opened 2026-12-03T07:00+00:00 (E5)
- base_momentum SOLUSDT SHORT @ 66.99, stop 69.47, 1.0x, opened 2026-12-03T08:00+00:00 (E5)
- base_trend SOLUSDT SHORT @ 67.00, stop 69.48, 1.0x, opened 2026-12-03T08:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 56,105.22, stop 52,608.00, 2.0x, opened 2026-12-03T08:00+00:00 (E5)
- council BTCUSDT SHORT @ 55,872.02, stop 55,816.15, 4.6x, opened 2026-12-03T09:00+00:00 (E5)
- council_rules BTCUSDT SHORT @ 55,899.32, stop 57,577.11, 1.1x, opened 2026-12-03T09:00+00:00 (E5)
- council_rules SOLUSDT SHORT @ 66.77, stop 69.25, 1.0x, opened 2026-12-03T09:00+00:00 (E5)
