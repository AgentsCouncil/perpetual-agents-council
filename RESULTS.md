# Results

Generated 2026-11-09T15:10+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding. From E5, market fills also lose 2 bps and a stop past the candle's open fills at the open. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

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
| base_long | 23 | -17.33 | 30% | -0.28 | +0.55 / -0.64 | 0.38 | -48% | 6 | 0 | 0 |
| base_momentum | 20 | +5.05 | 45% | +0.06 | +0.98 / -0.69 | 1.17 | 6% | 8 | 0 | 0 |
| base_random | 24 | +5.38 | 50% | +0.02 | +0.81 / -0.76 | 1.06 | 2% | 8 | 0 | 0 |
| base_rr | 2 | -9.84 | 0% | -0.77 | — / -0.77 | 0.00 | — | 0 | 0 | 0 |
| council | 30 | -23.67 | 30% | -0.17 | +0.66 / -0.53 | 0.54 | -15% | 6 | 3 | 0 |
| council_evolving | 30 | -4.87 | 37% | -0.08 | +0.62 / -0.49 | 0.73 | -11% | 6 | 15 | 0 |
| council_rr | 1 | -10.41 | 0% | -1.05 | — / -1.05 | 0.00 | — | 0 | 0 | 0 |
| council_rules | 21 | +1.79 | 48% | +0.05 | +0.91 / -0.73 | 1.14 | 6% | 7 | 0 | 0 |

## Open positions

- base_dca BTCUSDT LONG @ 76,356.17, stop 54,888.77, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca ETHUSDT LONG @ 2,192.34, stop 1,386.54, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_dca SOLUSDT LONG @ 90.04, stop 54.03, 2.0x, opened 2026-11-02T00:00+00:00 (E4)
- base_momentum SOLUSDT SHORT @ 87.70, stop 87.61, 1.3x, opened 2026-11-09T02:00+00:00 (E5)
- base_momentum ETHUSDT SHORT @ 2,146.25, stop 2,144.10, 1.0x, opened 2026-11-09T03:00+00:00 (E5)
- base_long BTCUSDT LONG @ 74,446.09, stop 73,224.37, 1.0x, opened 2026-11-09T06:00+00:00 (E5)
- base_random BTCUSDT LONG @ 74,443.29, stop 73,224.37, 1.0x, opened 2026-11-09T06:00+00:00 (E5)
- base_long ETHUSDT LONG @ 2,109.15, stop 2,044.71, 1.0x, opened 2026-11-09T07:00+00:00 (E5)
- base_long SOLUSDT LONG @ 85.90, stop 83.42, 1.0x, opened 2026-11-09T07:00+00:00 (E5)
- base_random SOLUSDT LONG @ 85.87, stop 83.39, 1.0x, opened 2026-11-09T07:00+00:00 (E5)
- base_random ETHUSDT SHORT @ 2,088.88, stop 2,149.98, 1.0x, opened 2026-11-09T08:00+00:00 (E5)
- council ETHUSDT SHORT @ 2,123.39, stop 2,160.00, 1.0x, opened 2026-11-09T09:00+00:00 (E5)
- council_rules BTCUSDT SHORT @ 74,602.18, stop 75,809.32, 1.0x, opened 2026-11-09T09:00+00:00 (E5)
- council_rules ETHUSDT SHORT @ 2,125.30, stop 2,186.41, 1.0x, opened 2026-11-09T09:00+00:00 (E5)
- council_rules SOLUSDT SHORT @ 87.13, stop 89.86, 1.0x, opened 2026-11-09T09:00+00:00 (E5)
- base_momentum BTCUSDT SHORT @ 74,228.75, stop 75,435.89, 1.0x, opened 2026-11-09T10:00+00:00 (E5)
