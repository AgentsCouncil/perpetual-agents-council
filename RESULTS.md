# Results

Generated 2026-11-13T10:53+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding. From E5, market fills also lose 2 bps and a stop past the candle's open fills at the open. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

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
| base_long | 43 | -50.07 | 30% | -0.44 | +0.45 / -0.83 | 0.24 | -89% | 7 | 0 | 0 |
| base_momentum | 34 | +3.94 | 44% | +0.00 | +1.01 / -0.79 | 1.01 | 0% | 14 | 0 | 0 |
| base_random | 39 | +6.70 | 54% | +0.02 | +0.76 / -0.86 | 1.04 | 2% | 13 | 0 | 0 |
| base_rr | 4 | -30.51 | 0% | -0.91 | — / -0.91 | 0.00 | -242% | 0 | 0 | 0 |
| council | 64 | -49.53 | 30% | -0.19 | +0.53 / -0.49 | 0.46 | -21% | 11 | 10 | 0 |
| council_evolving | 49 | -17.70 | 33% | -0.07 | +0.57 / -0.38 | 0.72 | -12% | 9 | 17 | 0 |
| council_rr | 1 | -10.41 | 0% | -1.05 | — / -1.05 | 0.00 | — | 0 | 0 | 0 |
| council_rules | 33 | +17.44 | 64% | +0.22 | +0.77 / -0.76 | 1.79 | 22% | 13 | 0 | 0 |

## Open positions

- base_dca BTCUSDT LONG @ 76,356.17, stop 54,888.77, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca ETHUSDT LONG @ 2,192.34, stop 1,386.54, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca SOLUSDT LONG @ 90.04, stop 54.03, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- council_evolving BTCUSDT SHORT @ 75,283.50, stop 86,353.43, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 2,133.28, stop 2,587.19, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 86.71, stop 112.29, 2.0x, opened 2026-11-10T00:00+00:00 (E5)
- council BTCUSDT SHORT @ 73,740.90, stop 90,341.56, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- council ETHUSDT SHORT @ 2,051.38, stop 2,927.16, 2.0x, opened 2026-11-11T00:00+00:00 (E5)
- base_momentum ETHUSDT SHORT @ 2,010.27, stop 2,008.26, 1.0x, opened 2026-11-12T14:00+00:00 (E5)
- base_random ETHUSDT SHORT @ 2,010.27, stop 2,008.26, 1.0x, opened 2026-11-12T14:00+00:00 (E5)
- base_momentum SOLUSDT SHORT @ 81.25, stop 81.17, 1.0x, opened 2026-11-12T14:00+00:00 (E5)
- base_long BTCUSDT LONG @ 68,741.55, stop 67,198.12, 1.4x, opened 2026-11-13T04:00+00:00 (E5)
- base_momentum BTCUSDT SHORT @ 68,714.05, stop 70,257.48, 1.2x, opened 2026-11-13T04:00+00:00 (E5)
- base_long ETHUSDT LONG @ 1,929.98, stop 1,875.86, 1.0x, opened 2026-11-13T04:00+00:00 (E5)
- base_long SOLUSDT LONG @ 78.34, stop 75.91, 1.0x, opened 2026-11-13T04:00+00:00 (E5)
- base_random SOLUSDT SHORT @ 78.27, stop 80.70, 1.0x, opened 2026-11-13T04:00+00:00 (E5)
- council_rules SOLUSDT SHORT @ 78.30, stop 80.73, 1.0x, opened 2026-11-13T04:00+00:00 (E5)
- base_random BTCUSDT SHORT @ 68,030.59, stop 69,574.02, 1.2x, opened 2026-11-13T06:00+00:00 (E5)
- council_rules BTCUSDT SHORT @ 69,146.17, stop 70,689.59, 1.3x, opened 2026-11-13T07:00+00:00 (E5)
- council SOLUSDT SHORT @ 79.73, stop 80.43, 4.6x, opened 2026-11-13T08:00+00:00 (E5)
