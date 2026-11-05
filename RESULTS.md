# Results

Generated 2026-11-04T19:57+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding, no slippage model. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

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
| base_long | 18 | -2.87 | 50% | -0.06 | +0.95 / -1.07 | 0.89 | -6% | 9 | 0 | 0 |
| base_momentum | 15 | +5.70 | 67% | +0.18 | +0.80 / -1.08 | 1.49 | 15% | 9 | 0 | 0 |
| base_rr | 1 | -10.35 | 0% | -1.04 | — / -1.04 | 0.00 | — | 0 | 0 | 0 |
| council | 10 | -1.12 | 40% | +0.02 | +0.49 / -0.30 | 1.11 | 3% | 2 | 7 | 0 |
| council_evolving | 8 | -1.65 | 62% | -0.10 | +0.11 / -0.43 | 0.41 | -25% | 0 | 15 | 0 |

## Open positions

- base_dca BTCUSDT LONG @ 78,360.10, stop 54,888.77, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca ETHUSDT LONG @ 2,279.23, stop 1,386.54, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca SOLUSDT LONG @ 94.71, stop 54.03, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_rr SOLUSDT LONG @ 92.25, stop 93.09, 3.3x, opened 2026-11-04T05:00+00:00 (E4)
- base_long BTCUSDT LONG @ 78,149.90, stop 78,228.05, 1.0x, opened 2026-11-04T08:00+00:00 (E4)
- base_long ETHUSDT LONG @ 2,381.11, stop 2,383.49, 1.0x, opened 2026-11-04T15:00+00:00 (E4)
- base_momentum ETHUSDT LONG @ 2,381.11, stop 2,383.49, 1.0x, opened 2026-11-04T15:00+00:00 (E4)
- base_momentum BTCUSDT LONG @ 80,405.20, stop 78,254.16, 1.0x, opened 2026-11-04T16:00+00:00 (E4)
- base_long SOLUSDT LONG @ 96.94, stop 92.94, 1.0x, opened 2026-11-04T16:00+00:00 (E4)
- base_momentum SOLUSDT LONG @ 96.94, stop 92.94, 1.0x, opened 2026-11-04T16:00+00:00 (E4)
- council BTCUSDT LONG @ 80,332.30, stop 78,181.26, 1.0x, opened 2026-11-04T19:00+00:00 (E4)
- council_evolving BTCUSDT LONG @ 80,332.30, stop 78,181.26, 1.0x, opened 2026-11-04T19:00+00:00 (E4)
