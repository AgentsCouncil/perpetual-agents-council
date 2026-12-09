# Results

Generated 2026-12-09T09:44+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding. From E5, market fills also lose 2 bps and a stop past the candle's open fills at the open. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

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
| base_long | 150 | -103.78 | 35% | -0.31 | +0.64 / -0.84 | 0.42 | -49% | 36 | 0 | 0 |
| base_momentum | 141 | +5.99 | 46% | -0.02 | +0.84 / -0.75 | 0.95 | -2% | 47 | 0 | 0 |
| base_random | 145 | -4.70 | 49% | -0.03 | +0.77 / -0.80 | 0.92 | -4% | 47 | 0 | 0 |
| base_rr | 10 | -5.79 | 40% | -0.10 | +1.00 / -0.84 | 0.80 | -10% | 0 | 0 | 0 |
| base_trend | 82 | +19.53 | 56% | +0.15 | +0.85 / -0.74 | 1.47 | 16% | 34 | 0 | 0 |
| council | 257 | -71.06 | 39% | -0.09 | +0.47 / -0.43 | 0.68 | -12% | 53 | 124 | 0 |
| council_ai3 | 7 | -37.28 | 43% | -0.05 | +1.03 / -0.86 | 0.90 | -5% | 3 | 0 | 0 |
| council_code | 10 | +298.61 | 40% | +0.98 | +3.09 / -0.42 | 4.91 | 35% | 0 | 0 | 0 |
| council_evolving | 107 | +179.32 | 47% | +0.09 | +0.70 / -0.44 | 1.38 | 10% | 29 | 30 | 0 |
| council_ai2 | 15 | -117.09 | 13% | -0.38 | +1.10 / -0.61 | 0.28 | -124% | 1 | 0 | 0 |
| council_planner | 17 | +4.84 | 47% | -0.01 | +1.62 / -1.45 | 0.99 | -1% | 1 | 1 | 0 |
| council_rr | 8 | +9.14 | 38% | +0.14 | +2.09 / -1.04 | 1.21 | 8% | 0 | 0 | 0 |
| council_rules | 123 | +47.16 | 62% | +0.17 | +0.75 / -0.75 | 1.60 | 18% | 52 | 0 | 0 |

### E5: simultaneous experiments

Simultaneous experiments: strategies tested next to the learning council, outside its meetings, to find what could later be adapted to it. Until the next epoch they size their positions from the learning arm's capital; their results never enter `council_evolving`'s numbers.

| account | trades | net PnL (USDT) | win rate | expectancy (R) | avg win / loss (R) | profit factor | MFE capture | reached a target | board stop moves | cut by epoch end |
|---|---|---|---|---|---|---|---|---|---|---|
| theses experiment (the Strategist agent's theses) | 43 | -125.92 | 40% | -0.28 | +0.34 / -0.68 | 0.33 | -81% | 13 | 0 | 0 |
| trend experiment (a weekly trend rule) | 6 | +9.27 | 33% | +0.04 | +0.59 / -0.23 | 1.29 | 4% | 0 | 0 | 0 |

## Open positions

- core experiment (a months-long campaign) BTCUSDT SHORT @ 67,469.02, stop 86,353.43, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- core experiment (a months-long campaign) ETHUSDT SHORT @ 1,887.59, stop 2,587.19, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- core experiment (a months-long campaign) SOLUSDT SHORT @ 77.00, stop 112.29, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council BTCUSDT SHORT @ 64,424.45, stop 90,341.56, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council ETHUSDT SHORT @ 1,792.32, stop 2,927.16, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- trend experiment (a weekly trend rule) BTCUSDT SHORT @ 62,882.62, stop 50,187.51, 5.0x, opened 2026-11-23T16:00+00:00 (E5)
- trend experiment (a weekly trend rule) SOLUSDT SHORT @ 71.25, stop 64.73, 5.0x, opened 2026-12-03T04:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 69.67, stop 63.07, 3.0x, opened 2026-12-03T21:20+00:00 (E5)
- council_code ETHUSDT SHORT @ 1,428.31, stop 1,546.49, 10.0x, opened 2026-12-06T12:30+00:00 (E5)
- council_code SOLUSDT SHORT @ 61.31, stop 66.47, 10.0x, opened 2026-12-06T12:30+00:00 (E5)
- theses experiment (the Strategist agent's theses) ETHUSDT SHORT @ 1,434.37, stop 1,814.03, 2.0x, opened 2026-12-06T13:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) ETHUSDT SHORT @ 1,434.37, stop 1,814.03, 2.0x, opened 2026-12-06T13:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) ETHUSDT SHORT @ 1,434.37, stop 1,814.03, 2.0x, opened 2026-12-06T13:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) BTCUSDT SHORT @ 47,207.06, stop 67,155.71, 2.0x, opened 2026-12-07T03:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) BTCUSDT SHORT @ 47,207.06, stop 67,155.71, 2.0x, opened 2026-12-07T03:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) BTCUSDT SHORT @ 47,207.06, stop 67,155.71, 2.0x, opened 2026-12-07T03:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,466.08, stop 1,529.10, 5.0x, opened 2026-12-07T04:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) SOLUSDT SHORT @ 62.69, stop 77.20, 2.0x, opened 2026-12-07T10:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) SOLUSDT SHORT @ 62.69, stop 77.20, 2.0x, opened 2026-12-07T10:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) SOLUSDT SHORT @ 62.69, stop 77.20, 2.0x, opened 2026-12-07T10:00+00:00 (E5)
- trend experiment (a weekly trend rule) ETHUSDT SHORT @ 1,477.62, stop 1,754.25, 5.2x, opened 2026-12-07T12:00+00:00 (E5)
- base_momentum BTCUSDT SHORT @ 47,646.47, stop 49,484.71, 1.0x, opened 2026-12-08T11:00+00:00 (E5)
- base_random BTCUSDT SHORT @ 47,664.07, stop 49,502.30, 1.0x, opened 2026-12-08T11:00+00:00 (E5)
- base_trend BTCUSDT SHORT @ 47,664.07, stop 49,502.30, 1.0x, opened 2026-12-08T11:00+00:00 (E5)
- base_trend ETHUSDT SHORT @ 1,453.82, stop 1,525.75, 1.0x, opened 2026-12-08T11:00+00:00 (E5)
- base_long ETHUSDT LONG @ 1,448.11, stop 1,394.13, 1.0x, opened 2026-12-08T14:00+00:00 (E5)
- base_random ETHUSDT SHORT @ 1,447.46, stop 1,525.08, 1.0x, opened 2026-12-08T14:00+00:00 (E5)
- base_long BTCUSDT LONG @ 46,693.54, stop 44,550.50, 1.0x, opened 2026-12-08T15:00+00:00 (E5)
- base_trend SOLUSDT SHORT @ 60.69, stop 63.30, 1.0x, opened 2026-12-08T19:00+00:00 (E5)
- council_rules SOLUSDT SHORT @ 59.88, stop 63.27, 1.0x, opened 2026-12-08T21:00+00:00 (E5)
- base_momentum ETHUSDT LONG @ 1,435.74, stop 1,388.11, 1.0x, opened 2026-12-09T02:00+00:00 (E5)
- base_long SOLUSDT LONG @ 60.04, stop 58.22, 1.0x, opened 2026-12-09T02:00+00:00 (E5)
- base_random SOLUSDT SHORT @ 60.02, stop 63.25, 1.0x, opened 2026-12-09T02:00+00:00 (E5)
- base_momentum SOLUSDT LONG @ 59.65, stop 57.61, 1.0x, opened 2026-12-09T07:00+00:00 (E5)
- council_rules BTCUSDT LONG @ 48,381.77, stop 45,795.79, 1.0x, opened 2026-12-09T09:00+00:00 (E5)
