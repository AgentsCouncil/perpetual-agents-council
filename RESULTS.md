# Results

Generated 2026-12-14T11:51+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding. From E5, market fills also lose 2 bps and a stop past the candle's open fills at the open. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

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
| base_long | 167 | -108.02 | 37% | -0.30 | +0.63 / -0.83 | 0.44 | -46% | 39 | 0 | 0 |
| base_momentum | 158 | -3.22 | 44% | -0.04 | +0.83 / -0.73 | 0.90 | -5% | 49 | 0 | 0 |
| base_random | 164 | -15.92 | 47% | -0.06 | +0.77 / -0.80 | 0.85 | -7% | 50 | 0 | 0 |
| base_rr | 10 | -5.79 | 40% | -0.10 | +1.00 / -0.84 | 0.80 | -10% | 0 | 0 | 0 |
| base_trend | 99 | +19.38 | 55% | +0.13 | +0.83 / -0.71 | 1.40 | 14% | 38 | 0 | 0 |
| council | 292 | -75.96 | 38% | -0.08 | +0.46 / -0.42 | 0.68 | -12% | 59 | 142 | 0 |
| council_ai3 | 7 | -37.28 | 43% | -0.05 | +1.03 / -0.86 | 0.90 | -5% | 3 | 0 | 0 |
| council_code | 12 | +242.92 | 33% | +0.70 | +3.09 / -0.49 | 3.15 | 29% | 0 | 0 | 0 |
| council_evolving | 110 | +171.51 | 46% | +0.08 | +0.70 / -0.46 | 1.33 | 9% | 29 | 30 | 0 |
| council_ai2 | 15 | -117.09 | 13% | -0.38 | +1.10 / -0.61 | 0.28 | -124% | 1 | 0 | 0 |
| council_planner | 21 | +7.18 | 52% | +0.00 | +1.24 / -1.35 | 1.01 | 0% | 1 | 1 | 0 |
| council_rr | 8 | +9.14 | 38% | +0.14 | +2.09 / -1.04 | 1.21 | 8% | 0 | 0 | 0 |
| council_rules | 134 | +52.56 | 61% | +0.18 | +0.74 / -0.71 | 1.64 | 19% | 56 | 0 | 0 |

### E5: simultaneous experiments

Simultaneous experiments: strategies tested next to the learning council, outside its meetings, to find what could later be adapted to it. Until the next epoch they size their positions from the learning arm's capital; their results never enter `council_evolving`'s numbers.

| account | trades | net PnL (USDT) | win rate | expectancy (R) | avg win / loss (R) | profit factor | MFE capture | reached a target | board stop moves | cut by epoch end |
|---|---|---|---|---|---|---|---|---|---|---|
| theses experiment (the Strategist agent's theses) | 49 | -123.52 | 41% | -0.22 | +0.34 / -0.61 | 0.38 | -69% | 13 | 0 | 0 |
| trend experiment (a weekly trend rule) | 7 | +50.43 | 43% | +0.32 | +1.04 / -0.23 | 3.42 | 23% | 0 | 0 | 0 |

## Open positions

- core experiment (a months-long campaign) BTCUSDT SHORT @ 67,469.02, stop 86,353.43, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- core experiment (a months-long campaign) ETHUSDT SHORT @ 1,887.59, stop 2,587.19, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- core experiment (a months-long campaign) SOLUSDT SHORT @ 77.00, stop 112.29, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council BTCUSDT SHORT @ 64,424.45, stop 90,341.56, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council ETHUSDT SHORT @ 1,792.32, stop 2,927.16, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- trend experiment (a weekly trend rule) SOLUSDT SHORT @ 71.25, stop 64.49, 5.0x, opened 2026-12-03T04:00+00:00 (E5)
- council_code SOLUSDT SHORT @ 61.31, stop 61.24, 10.0x, opened 2026-12-06T12:30+00:00 (E5)
- theses experiment (the Strategist agent's theses) BTCUSDT SHORT @ 47,207.06, stop 67,155.71, 2.0x, opened 2026-12-07T03:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) BTCUSDT SHORT @ 47,207.06, stop 67,155.71, 2.0x, opened 2026-12-07T03:00+00:00 (E5)
- theses experiment (the Strategist agent's theses) BTCUSDT SHORT @ 47,207.06, stop 67,155.71, 2.0x, opened 2026-12-07T03:00+00:00 (E5)
- trend experiment (a weekly trend rule) ETHUSDT SHORT @ 1,477.62, stop 1,683.90, 5.2x, opened 2026-12-07T12:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 49,766.14, stop 49,716.38, 3.0x, opened 2026-12-09T20:00+00:00 (E5)
- council_code BTCUSDT SHORT @ 49,822.73, stop 49,268.70, 10.0x, opened 2026-12-09T20:00+00:00 (E5)
- trend experiment (a weekly trend rule) BTCUSDT SHORT @ 49,873.12, stop 52,080.18, 3.9x, opened 2026-12-09T20:00+00:00 (E5)
- base_dca BTCUSDT LONG @ 50,299.90, stop 37,379.45, 2.0x, opened 2026-12-10T00:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,480.41, stop 1,502.96, 5.0x, opened 2026-12-10T08:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 57.43, stop 58.90, 5.0x, opened 2026-12-13T12:00+00:00 (E5)
- base_long BTCUSDT LONG @ 47,632.22, stop 46,653.69, 1.1x, opened 2026-12-13T12:00+00:00 (E5)
- base_momentum BTCUSDT SHORT @ 47,604.08, stop 48,873.54, 1.0x, opened 2026-12-13T12:00+00:00 (E5)
- council_code ETHUSDT SHORT @ 1,474.79, stop 1,502.07, 10.0x, opened 2026-12-13T13:00+00:00 (E5)
- council_rules BTCUSDT SHORT @ 47,825.33, stop 47,777.51, 1.0x, opened 2026-12-13T16:00+00:00 (E5)
- base_trend BTCUSDT SHORT @ 47,611.18, stop 48,870.21, 1.0x, opened 2026-12-13T17:00+00:00 (E5)
- council_rules ETHUSDT SHORT @ 1,468.61, stop 1,501.91, 1.0x, opened 2026-12-13T17:00+00:00 (E5)
- base_long SOLUSDT LONG @ 57.48, stop 55.77, 1.0x, opened 2026-12-13T17:00+00:00 (E5)
- base_trend ETHUSDT SHORT @ 1,474.60, stop 1,501.66, 1.2x, opened 2026-12-13T20:00+00:00 (E5)
- base_random SOLUSDT LONG @ 57.67, stop 55.78, 1.0x, opened 2026-12-13T22:00+00:00 (E5)
- base_trend SOLUSDT SHORT @ 57.66, stop 58.88, 1.1x, opened 2026-12-13T22:00+00:00 (E5)
- base_momentum SOLUSDT LONG @ 57.48, stop 56.37, 1.2x, opened 2026-12-14T00:00+00:00 (E5)
- base_random ETHUSDT SHORT @ 1,479.82, stop 1,501.20, 1.6x, opened 2026-12-14T03:00+00:00 (E5)
- council BTCUSDT SHORT @ 47,447.11, stop 47,399.66, 5.1x, opened 2026-12-14T07:00+00:00 (E5)
- base_random BTCUSDT LONG @ 46,903.88, stop 46,028.63, 1.2x, opened 2026-12-14T10:00+00:00 (E5)
- base_long ETHUSDT LONG @ 1,463.15, stop 1,437.55, 1.3x, opened 2026-12-14T10:00+00:00 (E5)
- base_momentum ETHUSDT SHORT @ 1,462.57, stop 1,501.45, 1.0x, opened 2026-12-14T10:00+00:00 (E5)
- council_rules SOLUSDT SHORT @ 57.43, stop 58.86, 1.0x, opened 2026-12-14T10:00+00:00 (E5)
