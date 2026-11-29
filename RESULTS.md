# Results

Generated 2026-11-27T09:35+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding. From E5, market fills also lose 2 bps and a stop past the candle's open fills at the open. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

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
| base_long | 101 | -85.74 | 33% | -0.36 | +0.65 / -0.85 | 0.37 | -60% | 24 | 0 | 0 |
| base_momentum | 92 | +8.90 | 45% | -0.01 | +0.87 / -0.71 | 0.99 | -1% | 33 | 0 | 0 |
| base_random | 98 | -9.00 | 46% | -0.08 | +0.79 / -0.81 | 0.83 | -9% | 31 | 0 | 0 |
| base_rr | 9 | -42.48 | 33% | -0.54 | +0.05 / -0.84 | 0.03 | -75% | 0 | 0 | 0 |
| base_trend | 42 | +4.95 | 52% | +0.09 | +0.79 / -0.69 | 1.26 | 9% | 18 | 0 | 0 |
| council | 178 | -71.28 | 34% | -0.13 | +0.45 / -0.42 | 0.54 | -19% | 31 | 72 | 0 |
| council_ai3 | 6 | -31.85 | 50% | +0.00 | +1.03 / -1.03 | 1.00 | 0% | 3 | 0 | 0 |
| council_evolving | 113 | +36.18 | 42% | +0.01 | +0.57 / -0.41 | 1.04 | 1% | 32 | 27 | 0 |
| council_ai2 | 13 | -110.13 | 8% | -0.40 | +2.05 / -0.60 | 0.28 | -127% | 1 | 0 | 0 |
| council_planner | 5 | -5.96 | 40% | -0.56 | +1.63 / -2.03 | 0.54 | -42% | 1 | 0 | 0 |
| council_rr | 5 | -50.96 | 0% | -1.04 | — / -1.04 | 0.00 | -361% | 0 | 0 | 0 |
| council_rules | 81 | +27.27 | 58% | +0.14 | +0.78 / -0.75 | 1.43 | 14% | 34 | 0 | 0 |

## Open positions

- base_dca BTCUSDT LONG @ 70,732.79, stop 54,888.77, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca ETHUSDT LONG @ 2,022.19, stop 1,386.54, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca SOLUSDT LONG @ 81.44, stop 54.03, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- council_evolving BTCUSDT SHORT @ 69,236.70, stop 86,353.43, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,940.40, stop 2,587.19, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 78.31, stop 112.29, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council BTCUSDT SHORT @ 67,801.63, stop 90,341.56, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council ETHUSDT SHORT @ 1,877.25, stop 2,927.16, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 63,510.70, stop 78,598.00, 2.0x, opened 2026-11-23T14:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 63,510.70, stop 78,598.00, 2.0x, opened 2026-11-23T14:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 63,510.70, stop 78,598.00, 2.0x, opened 2026-11-23T14:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 62,882.62, stop 65,117.30, 5.0x, opened 2026-11-23T16:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,732.39, stop 1,872.03, 5.0x, opened 2026-11-23T20:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 61,244.35, stop 52,608.00, 2.0x, opened 2026-11-24T00:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 70.91, stop 55.20, 2.0x, opened 2026-11-24T03:00+00:00 (E5)
- council_rr BTCUSDT SHORT @ 60,389.82, stop 62,712.02, 2.6x, opened 2026-11-24T06:00+00:00 (E5)
- base_rr BTCUSDT SHORT @ 60,389.92, stop 62,712.02, 2.6x, opened 2026-11-24T06:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 59,991.80, stop 52,608.00, 2.0x, opened 2026-11-24T10:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 70.85, stop 77.01, 5.0x, opened 2026-11-24T12:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,639.55, stop 1,641.19, 2.0x, opened 2026-11-25T08:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,639.55, stop 1,641.19, 2.0x, opened 2026-11-25T08:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,639.55, stop 1,641.19, 2.0x, opened 2026-11-25T08:00+00:00 (E5)
- council_evolving ETHUSDT LONG @ 1,639.55, stop 1,641.19, 2.0x, opened 2026-11-25T08:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 58,037.61, stop 52,608.00, 2.0x, opened 2026-11-25T14:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 66.76, stop 55.20, 2.0x, opened 2026-11-25T14:00+00:00 (E5)
- council_ai2 BTCUSDT SHORT @ 60,351.20, stop 62,252.93, 10.0x, opened 2026-11-25T19:20+00:00 (E5)
- council_ai3 BTCUSDT SHORT @ 60,914.65, stop 62,936.10, 10.0x, opened 2026-11-26T00:10+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 60,914.65, stop 62,729.54, 10.0x, opened 2026-11-26T00:10+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 71.16, stop 74.58, 10.0x, opened 2026-11-26T04:00+00:00 (E5)
- base_long BTCUSDT LONG @ 60,846.87, stop 60,907.71, 1.0x, opened 2026-11-26T14:00+00:00 (E5)
- base_long SOLUSDT LONG @ 71.16, stop 71.24, 1.0x, opened 2026-11-26T14:00+00:00 (E5)
- base_long ETHUSDT LONG @ 1,695.54, stop 1,697.23, 1.0x, opened 2026-11-26T16:00+00:00 (E5)
- base_momentum SOLUSDT LONG @ 71.04, stop 71.12, 1.0x, opened 2026-11-26T18:00+00:00 (E5)
- council_rules BTCUSDT LONG @ 60,668.33, stop 60,729.00, 1.0x, opened 2026-11-27T00:00+00:00 (E5)
- base_momentum BTCUSDT LONG @ 61,486.09, stop 60,189.17, 1.0x, opened 2026-11-27T03:00+00:00 (E5)
- base_trend BTCUSDT SHORT @ 61,439.21, stop 62,736.14, 1.0x, opened 2026-11-27T03:00+00:00 (E5)
- base_random ETHUSDT LONG @ 1,727.56, stop 1,684.00, 1.0x, opened 2026-11-27T03:00+00:00 (E5)
- base_trend ETHUSDT SHORT @ 1,726.50, stop 1,770.06, 1.0x, opened 2026-11-27T03:00+00:00 (E5)
- council_rules SOLUSDT SHORT @ 72.60, stop 74.65, 1.0x, opened 2026-11-27T04:00+00:00 (E5)
- base_momentum ETHUSDT LONG @ 1,741.34, stop 1,695.29, 1.0x, opened 2026-11-27T06:00+00:00 (E5)
- council_rules ETHUSDT LONG @ 1,741.33, stop 1,695.28, 1.0x, opened 2026-11-27T06:00+00:00 (E5)
- base_random SOLUSDT SHORT @ 73.04, stop 75.09, 1.0x, opened 2026-11-27T06:00+00:00 (E5)
- council_ai2 ETHUSDT SHORT @ 1,733.23, stop 1,779.28, 10.0x, opened 2026-11-27T07:00+00:00 (E5)
- base_random BTCUSDT SHORT @ 61,734.45, stop 63,072.84, 1.0x, opened 2026-11-27T09:00+00:00 (E5)
