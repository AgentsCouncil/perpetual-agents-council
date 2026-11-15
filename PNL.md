# PnL evolution

Paper trading, virtual money. Each account started with 1,000 USDT. Current test period: epoch E5. Generated 2026-11-13 10:53 UTC.

Realized results only: open positions count when they close. The samples are too small to mean anything yet.

![Cumulative realized result per account](charts/pnl.svg)

## Result per day (USDT)

| day (UTC) | `council` | `council_evolving` | `council_rr` | `council_rules` | `base_long` | `base_momentum` | `base_rr` | `base_random` |
|---|---|---|---|---|---|---|---|---|
| 2026-11-05 | +6.50 | -2.16 | -10.41 | +3.58 | -8.04 | 0.00 | 0.00 | -0.88 |
| 2026-11-06 | -3.35 | -3.20 | 0.00 | +2.01 | -0.81 | +7.83 | 0.00 | +3.05 |
| 2026-11-07 | -11.92 | -0.86 | 0.00 | +0.13 | -1.41 | -1.48 | 0.00 | -0.16 |
| 2026-11-08 | -3.24 | +4.04 | 0.00 | +6.06 | -7.58 | +5.13 | -9.84 | +8.00 |
| 2026-11-09 | -10.11 | -3.80 | 0.00 | -9.99 | +0.52 | -6.36 | 0.00 | -6.32 |
| 2026-11-10 | -17.48 | -3.13 | 0.00 | +1.31 | -12.98 | +8.37 | 0.00 | -4.89 |
| 2026-11-11 | -3.61 | -8.57 | 0.00 | +5.27 | +2.07 | -7.94 | 0.00 | +7.69 |
| 2026-11-12 | -3.95 | +2.08 | 0.00 | +3.29 | -10.58 | -7.53 | -20.67 | -1.49 |
| 2026-11-13 | -2.37 | -2.10 | 0.00 | +5.77 | -11.25 | +5.92 | 0.00 | +1.68 |
| **total** | **-49.53** | **-17.70** | **-10.41** | **+17.44** | **-50.07** | **+3.94** | **-30.51** | **+6.70** |

Every trade is listed in [results.json](results.json), and the summary by account in [RESULTS.md](RESULTS.md).
