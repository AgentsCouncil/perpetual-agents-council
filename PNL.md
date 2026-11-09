# PnL evolution

Paper trading, virtual money. Each account started with 1,000 USDT. Current test period: epoch E5. Generated 2026-11-09 15:10 UTC.

Realized results only: open positions count when they close. The samples are too small to mean anything yet.

![Cumulative realized result per account](charts/pnl.svg)

## Result per day (USDT)

| day (UTC) | `council` | `council_evolving` | `council_rr` | `base_long` | `base_momentum` | `base_rr` |
|---|---|---|---|---|---|---|
| 2026-11-05 | +6.50 | -2.16 | -10.41 | -8.04 | 0.00 | 0.00 |
| 2026-11-06 | -3.35 | -3.20 | 0.00 | -0.81 | +7.83 | 0.00 |
| 2026-11-07 | -11.92 | -0.86 | 0.00 | -1.41 | -1.48 | 0.00 |
| 2026-11-08 | -3.24 | +4.04 | 0.00 | -7.58 | +5.13 | -9.84 |
| 2026-11-09 | -11.66 | -2.68 | 0.00 | +0.52 | -6.43 | 0.00 |
| **total** | **-23.67** | **-4.87** | **-10.41** | **-17.33** | **+5.05** | **-9.84** |

Every trade is listed in [results.json](results.json), and the summary by account in [RESULTS.md](RESULTS.md).
