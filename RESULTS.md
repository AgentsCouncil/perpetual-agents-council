# Results

Generated 2026-11-21T17:32+00:00 UTC from the experiment's database. Paper trading: fills at the candle price with taker fees and funding. From E5, market fills also lose 2 bps and a stop past the candle's open fills at the open. Every closed position is listed in [results.json](results.json). R = profit or loss divided by the risk taken at entry.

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
| base_long | 81 | -94.98 | 26% | -0.50 | +0.48 / -0.84 | 0.20 | -99% | 12 | 0 | 0 |
| base_momentum | 68 | +22.18 | 50% | +0.10 | +0.92 / -0.71 | 1.29 | 10% | 28 | 0 | 0 |
| base_random | 75 | -10.51 | 47% | -0.10 | +0.72 / -0.82 | 0.77 | -12% | 21 | 0 | 0 |
| base_rr | 7 | -43.72 | 14% | -0.71 | +0.03 / -0.84 | 0.01 | -170% | 0 | 0 | 0 |
| base_trend | 20 | +10.02 | 70% | +0.32 | +0.77 / -0.74 | 2.45 | 27% | 12 | 0 | 0 |
| council | 135 | -66.06 | 34% | -0.15 | +0.49 / -0.48 | 0.53 | -20% | 24 | 54 | 0 |
| council_evolving | 92 | +129.23 | 47% | +0.06 | +0.56 / -0.39 | 1.28 | 8% | 29 | 27 | 0 |
| council_rr | 2 | -20.64 | 0% | -1.04 | — / -1.04 | 0.00 | — | 0 | 0 | 0 |
| council_rules | 62 | +40.93 | 68% | +0.30 | +0.79 / -0.73 | 2.26 | 27% | 30 | 0 | 0 |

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
- council_evolving BTCUSDT SHORT @ 64,014.89, stop 62,569.57, 3.0x, opened 2026-11-17T16:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,781.72, stop 1,800.21, 3.0x, opened 2026-11-17T16:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 72.30, stop 76.85, 5.0x, opened 2026-11-17T16:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 74.79, stop 52.80, 2.0x, opened 2026-11-18T01:00+00:00 (E5)
- council_evolving SOLUSDT LONG @ 74.79, stop 52.80, 2.0x, opened 2026-11-18T01:00+00:00 (E5)
- council_evolving BTCUSDT LONG @ 59,386.47, stop 48,772.00, 2.0x, opened 2026-11-20T16:00+00:00 (E5)
- base_long BTCUSDT LONG @ 56,783.35, stop 56,840.14, 1.0x, opened 2026-11-21T04:00+00:00 (E5)
- base_long SOLUSDT LONG @ 66.33, stop 66.40, 1.0x, opened 2026-11-21T04:00+00:00 (E5)
- base_random SOLUSDT LONG @ 66.34, stop 66.41, 1.0x, opened 2026-11-21T04:00+00:00 (E5)
- base_long ETHUSDT LONG @ 1,564.90, stop 1,566.47, 1.0x, opened 2026-11-21T05:00+00:00 (E5)
- council_evolving SOLUSDT SHORT @ 68.36, stop 71.27, 10.0x, opened 2026-11-21T06:50+00:00 (E5)
- base_random ETHUSDT LONG @ 1,629.20, stop 1,630.82, 1.0x, opened 2026-11-21T07:00+00:00 (E5)
- council_evolving BTCUSDT SHORT @ 60,629.07, stop 64,827.94, 10.0x, opened 2026-11-21T14:00+00:00 (E5)
- council_evolving ETHUSDT SHORT @ 1,702.98, stop 1,843.62, 10.0x, opened 2026-11-21T14:00+00:00 (E5)
- base_momentum BTCUSDT SHORT @ 60,633.17, stop 64,361.93, 1.0x, opened 2026-11-21T14:00+00:00 (E5)
- base_random BTCUSDT LONG @ 60,691.54, stop 57,622.24, 1.0x, opened 2026-11-21T14:00+00:00 (E5)
- base_trend BTCUSDT SHORT @ 60,633.17, stop 64,361.93, 1.0x, opened 2026-11-21T14:00+00:00 (E5)
- base_momentum ETHUSDT SHORT @ 1,703.17, stop 1,827.72, 1.0x, opened 2026-11-21T14:00+00:00 (E5)
- base_trend ETHUSDT SHORT @ 1,702.98, stop 1,827.72, 1.0x, opened 2026-11-21T14:00+00:00 (E5)
- council BTCUSDT SHORT @ 60,274.34, stop 61,042.62, 1.3x, opened 2026-11-21T15:00+00:00 (E5)
- council_rules BTCUSDT SHORT @ 60,282.14, stop 63,351.44, 1.0x, opened 2026-11-21T15:00+00:00 (E5)
- base_momentum SOLUSDT LONG @ 70.65, stop 67.82, 1.0x, opened 2026-11-21T15:00+00:00 (E5)
- council_rules ETHUSDT SHORT @ 1,680.67, stop 1,802.47, 1.0x, opened 2026-11-21T16:00+00:00 (E5)
- base_trend SOLUSDT SHORT @ 70.23, stop 75.11, 1.0x, opened 2026-11-21T16:00+00:00 (E5)
