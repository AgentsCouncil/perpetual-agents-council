# Results

Generated 2026-11-17T10:53+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding. From E5, market fills also lose 2 bps and a stop past the candle's open fills at the open. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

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
| base_long | 61 | -69.43 | 31% | -0.42 | +0.50 / -0.84 | 0.27 | -83% | 12 | 0 | 0 |
| base_momentum | 49 | +24.11 | 51% | +0.15 | +0.96 / -0.69 | 1.45 | 15% | 22 | 0 | 0 |
| base_random | 57 | -0.58 | 49% | -0.03 | +0.77 / -0.80 | 0.92 | -4% | 18 | 0 | 0 |
| base_rr | 4 | -30.51 | 0% | -0.91 | — / -0.91 | 0.00 | -242% | 0 | 0 | 0 |
| council | 92 | -59.50 | 32% | -0.18 | +0.53 / -0.50 | 0.48 | -22% | 16 | 33 | 0 |
| council_evolving | 68 | -2.66 | 41% | -0.00 | +0.51 / -0.36 | 0.99 | -0% | 18 | 25 | 0 |
| council_rr | 1 | -10.41 | 0% | -1.05 | — / -1.05 | 0.00 | — | 0 | 0 | 0 |
| council_rules | 43 | +31.97 | 67% | +0.29 | +0.79 / -0.73 | 2.23 | 27% | 19 | 0 | 0 |

## Open positions

- base_dca BTCUSDT LONG @ 70,732.79, stop 54,888.77, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca ETHUSDT LONG @ 2,022.19, stop 1,386.54, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca SOLUSDT LONG @ 81.44, stop 54.03, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- council_evolving BTCUSDT SHORT @ 71,729.06, stop 86,353.43, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 2,016.37, stop 2,587.19, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 80.83, stop 112.29, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council BTCUSDT SHORT @ 73,740.90, stop 90,341.56, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council ETHUSDT SHORT @ 2,051.38, stop 2,927.16, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 67,679.73, stop 48,772.00, 2.0x, opened 2026-11-14T03:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 65,692.94, stop 48,772.00, 2.0x, opened 2026-11-14T16:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 63,540.61, stop 48,772.00, 2.0x, opened 2026-11-14T23:00+00:00 (E5)
- base_rr BTCUSDT LONG @ 64,848.27, stop 61,625.46, 2.0x, opened 2026-11-15T20:00+00:00 (E5)
- base_rr ETHUSDT LONG @ 1,810.82, stop 1,698.60, 1.6x, opened 2026-11-16T01:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 71.84, stop 52.80, 2.0x, opened 2026-11-16T01:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 70.61, stop 74.48, 1.0x, opened 2026-11-16T09:00+00:00 (E5)
- council_rules BTCUSDT SHORT @ 64,363.72, stop 67,591.25, 1.0x, opened 2026-11-16T12:00+00:00 (E5)
- base_trend BTCUSDT SHORT @ 64,205.46, stop 67,591.25, 1.0x, opened 2026-11-16T13:00+00:00 (E5)
- base_trend ETHUSDT SHORT @ 1,801.36, stop 1,921.69, 1.0x, opened 2026-11-16T13:00+00:00 (E5)
- base_trend SOLUSDT SHORT @ 70.82, stop 74.20, 1.0x, opened 2026-11-16T13:00+00:00 (E5)
- council_rules SOLUSDT SHORT @ 70.79, stop 74.17, 1.0x, opened 2026-11-16T14:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,848.27, stop 1,923.21, 1.0x, opened 2026-11-16T14:40+00:00 (E5)
- base_long SOLUSDT LONG @ 71.57, stop 66.87, 1.0x, opened 2026-11-16T23:00+00:00 (E5)
- council_rules ETHUSDT SHORT @ 1,819.25, stop 1,876.70, 1.0x, opened 2026-11-17T00:00+00:00 (E5)
- base_long BTCUSDT LONG @ 64,560.91, stop 61,666.20, 1.0x, opened 2026-11-17T03:00+00:00 (E5)
- base_long ETHUSDT LONG @ 1,833.07, stop 1,761.81, 1.0x, opened 2026-11-17T04:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 64,862.03, stop 66,378.09, 1.0x, opened 2026-11-17T05:00+00:00 (E5)
- base_momentum BTCUSDT LONG @ 64,887.97, stop 63,036.17, 1.0x, opened 2026-11-17T05:00+00:00 (E5)
- base_random ETHUSDT LONG @ 1,829.54, stop 1,761.81, 1.0x, opened 2026-11-17T05:00+00:00 (E5)
- council BTCUSDT SHORT @ 64,193.16, stop 66,352.67, 1.0x, opened 2026-11-17T09:00+00:00 (E5)
- council ETHUSDT SHORT @ 1,815.77, stop 1,875.19, 1.0x, opened 2026-11-17T09:00+00:00 (E5)
- base_random BTCUSDT LONG @ 64,342.47, stop 62,655.89, 1.0x, opened 2026-11-17T10:00+00:00 (E5)
- base_momentum ETHUSDT LONG @ 1,810.56, stop 1,752.20, 1.0x, opened 2026-11-17T10:00+00:00 (E5)
- base_momentum SOLUSDT LONG @ 72.60, stop 69.33, 1.0x, opened 2026-11-17T10:00+00:00 (E5)
- base_random SOLUSDT LONG @ 72.60, stop 69.33, 1.0x, opened 2026-11-17T10:00+00:00 (E5)
