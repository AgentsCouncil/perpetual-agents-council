# PnL evolution

Paper trading, virtual money. Each account started with 1,000 USDT. Current test period: epoch E4. Generated 2026-11-04 18:46 UTC.

Realized results only: open positions count when they close. The samples are too small to mean anything yet.

![Cumulative realized result per account](charts/pnl.svg)

## Result per day (USDT)

| day (UTC) | `council` | `council_evolving` | `base_long` | `base_momentum` | `base_rr` |
|---|---|---|---|---|---|
| 2026-11-01 | -0.21 | +0.65 | -2.92 | 0.00 | 0.00 |
| 2026-11-02 | -0.62 | -2.68 | -5.61 | +4.04 | 0.00 |
| 2026-11-03 | -2.10 | +0.25 | +1.41 | -3.73 | 0.00 |
| 2026-11-04 | +1.80 | +0.13 | +4.25 | +5.39 | -10.35 |
| **total** | **-1.12** | **-1.65** | **-2.87** | **+5.70** | **-10.35** |

Every trade is listed in [results.json](results.json), and the summary by account in [RESULTS.md](RESULTS.md).
