# Results

Generated 2026-11-20T14:11+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding. From E5, market fills also lose 2 bps and a stop past the candle's open fills at the open. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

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
| base_long | 74 | -81.60 | 28% | -0.45 | +0.48 / -0.82 | 0.23 | -88% | 12 | 0 | 0 |
| base_momentum | 60 | +15.70 | 47% | +0.05 | +0.90 / -0.69 | 1.13 | 5% | 22 | 0 | 0 |
| base_random | 70 | -11.61 | 46% | -0.11 | +0.71 / -0.81 | 0.74 | -15% | 18 | 0 | 0 |
| base_rr | 6 | -33.84 | 17% | -0.66 | +0.03 / -0.80 | 0.01 | -176% | 0 | 0 | 0 |
| base_trend | 12 | +4.06 | 67% | +0.22 | +0.62 / -0.59 | 2.11 | 24% | 6 | 0 | 0 |
| council | 116 | -71.59 | 31% | -0.19 | +0.46 / -0.48 | 0.43 | -26% | 17 | 44 | 0 |
| council_evolving | 78 | -6.06 | 42% | -0.01 | +0.47 / -0.37 | 0.93 | -2% | 19 | 27 | 0 |
| council_rr | 2 | -20.64 | 0% | -1.04 | — / -1.04 | 0.00 | — | 0 | 0 | 0 |
| council_rules | 54 | +34.69 | 67% | +0.27 | +0.75 / -0.70 | 2.16 | 26% | 24 | 0 | 0 |

## Open positions

- base_dca BTCUSDT LONG @ 70,732.79, stop 54,888.77, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca ETHUSDT LONG @ 2,022.19, stop 1,386.54, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca SOLUSDT LONG @ 81.44, stop 54.03, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- council_evolving BTCUSDT SHORT @ 71,729.06, stop 86,353.43, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 2,016.37, stop 2,587.19, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 80.83, stop 112.29, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council BTCUSDT SHORT @ 70,226.35, stop 90,341.56, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council ETHUSDT SHORT @ 1,950.21, stop 2,927.16, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 67,679.73, stop 48,772.00, 2.0x, opened 2026-11-14T03:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 65,692.94, stop 48,772.00, 2.0x, opened 2026-11-14T16:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 63,540.61, stop 48,772.00, 2.0x, opened 2026-11-14T23:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 71.84, stop 52.80, 2.0x, opened 2026-11-16T01:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 64,014.89, stop 67,108.16, 3.0x, opened 2026-11-17T16:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,781.72, stop 1,951.76, 3.0x, opened 2026-11-17T16:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 72.30, stop 76.85, 5.0x, opened 2026-11-17T16:00+00:00 (E5)
- base_rr SOLUSDT LONG @ 73.20, stop 69.51, 2.0x, opened 2026-11-17T21:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 74.79, stop 52.80, 2.0x, opened 2026-11-18T01:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 74.79, stop 52.80, 2.0x, opened 2026-11-18T01:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 62,889.82, stop 62,826.93, 10.0x, opened 2026-11-19T00:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,804.04, stop 1,802.24, 10.0x, opened 2026-11-19T15:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 73.13, stop 76.38, 10.0x, opened 2026-11-19T17:00+00:00 (E5)
- council_rules BTCUSDT SHORT @ 62,664.06, stop 62,601.40, 1.0x, opened 2026-11-19T17:00+00:00 (E5)
- base_trend SOLUSDT SHORT @ 73.12, stop 76.08, 1.0x, opened 2026-11-19T17:00+00:00 (E5)
- base_momentum SOLUSDT SHORT @ 73.80, stop 73.72, 1.0x, opened 2026-11-19T18:00+00:00 (E5)
- base_momentum BTCUSDT SHORT @ 62,015.79, stop 63,460.70, 1.0x, opened 2026-11-19T21:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,740.23, stop 1,324.80, 2.0x, opened 2026-11-19T22:00+00:00 (E5)
- council_rules SOLUSDT SHORT @ 73.27, stop 73.19, 1.0x, opened 2026-11-20T00:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 61,973.60, stop 70,679.47, 2.0x, opened 2026-11-20T00:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 61,973.60, stop 70,679.47, 2.0x, opened 2026-11-20T00:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 61,973.60, stop 70,679.47, 2.0x, opened 2026-11-20T00:00+00:00 (E5)
- base_trend BTCUSDT SHORT @ 62,086.78, stop 63,433.17, 1.0x, opened 2026-11-20T01:00+00:00 (E5)
- base_long BTCUSDT LONG @ 61,585.31, stop 60,238.92, 1.0x, opened 2026-11-20T02:00+00:00 (E5)
- base_random BTCUSDT LONG @ 61,589.72, stop 60,243.32, 1.0x, opened 2026-11-20T02:00+00:00 (E5)
- base_long ETHUSDT LONG @ 1,736.21, stop 1,690.54, 1.0x, opened 2026-11-20T02:00+00:00 (E5)
- base_momentum ETHUSDT SHORT @ 1,735.81, stop 1,781.48, 1.0x, opened 2026-11-20T02:00+00:00 (E5)
- base_random ETHUSDT LONG @ 1,736.70, stop 1,691.03, 1.0x, opened 2026-11-20T02:00+00:00 (E5)
- council_rules ETHUSDT SHORT @ 1,736.00, stop 1,781.67, 1.0x, opened 2026-11-20T02:00+00:00 (E5)
- base_trend ETHUSDT SHORT @ 1,735.51, stop 1,781.18, 1.0x, opened 2026-11-20T02:00+00:00 (E5)
- council SOLUSDT SHORT @ 72.06, stop 74.01, 1.0x, opened 2026-11-20T10:00+00:00 (E5)
- base_long SOLUSDT LONG @ 71.14, stop 69.20, 1.0x, opened 2026-11-20T13:00+00:00 (E5)
- base_random SOLUSDT SHORT @ 71.14, stop 73.08, 1.0x, opened 2026-11-20T13:00+00:00 (E5)
