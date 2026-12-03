# Side study: a code-only strategy swarm

Generated 2026-12-03 09:43 UTC. Paper trading, virtual money. **This is a side study, not the council.**

## Where it came from

This study grew out of the council's own measurements:

1. **Most of what the council reads is already computed by code.** Trend, RSI, ATR, volume, where the price sits in its range: the agents receive these numbers and argue for a side. None of them needs an AI to be calculated, and a rule on them needs no AI to be applied.
2. **The side the agents pick, call by call, has been no better than chance so far.** When each agent's calls were scored against the move that followed, the correlation was about zero for every one of them.
3. **What separated good entries from bad ones was measurable by code.** In 60 days of public trades by 10 consistently profitable wallets on a public exchange, entries made after the price stretched against the side made +1.8% to +3.1% in 24 hours on average, and entries that chased a move already stretched lost -2.3% to -3.5%. The same split showed in the market at any hour, smaller.

So the question this study asks is simple: **if most indicators need no AI to decide, what do the AI agents add?**

## The point: compare

The answer can only come from a comparison on equal terms. Next to the council, on the same assets, the same days, the same paper engine, fees, funding, slippage and stop rules, we run the other design: six complete strategies written in code, with no AI and no vote, and an allocator that gives more risk to the ones doing well. Nothing in the swarm is read by the council, and nothing in the council is read by the swarm.

The result can go either way. The council's learning account changes its own rules from its results and decides when to hold or cut a trade; fixed rules cannot do that. If the council does better, that is evidence its agents add something. If this simple swarm does as well or better, the council has not shown it yet. Either answer tells us whether the project works, which is why this is published as a side study and not as a replacement.

## Design

- **Assets:** BTC, ETH and SOL perpetuals, closed 1-hour candles. One position per strategy and asset.
- **Two accounts**, 1,000 USDT each, through the council's own paper engine (the same fees, funding, slippage and stop rules):
  - `swarm_equal`: every strategy risks 1% of the starting balance a trade;
  - `swarm_alloc`: 1% times the allocator's weight. The weight is each strategy's result over the last 30 days, shrunk toward zero (sum of R / (trades + 10)); negative ones get nothing; normalised so that equal weights would be 1 each; capped at 3 (3% a trade).
- **Orders:** entries at a level are resting limit orders, valid 6 hours; the rest go at market.
- **The strategies:**

| strategy | rule |
|---|---|
| `pullback` | With the 4h trend, a 3-hour pullback not yet stretched (-1.5 to +0.5 ATR from the 20-hour average): a resting order 0.3 ATR better. Stop 1.5 ATR, target 3 ATR, 72 hours. |
| `fade_with_trend` | With the 4h trend, the price stretched against it (1.5 ATR from the 20-hour average, or RSI under 35 / over 65): a resting order 0.2 ATR better. Stop 1.5 ATR, target 3 ATR, 48 hours. |
| `capitulation` | Either side, a move driven far: RSI under 25 and 2.5 ATR under the 20-hour average (or over 75 and 2.5 ATR above): at market, against the move. Stop 2 ATR, target 3 ATR, 48 hours. |
| `breakout` | With the 4h trend, a close past the 24-hour high (low) on 3-hour volume 1.3 times its 48-hour mean: at market. Stop 2 ATR, target 4 ATR, 72 hours. |
| `range_revert` | In the middle of the 7-day range, the edge of the 24-hour range with RSI under 40 / over 60: a resting order 0.2 ATR better, toward the middle. Stop 1.2 ATR, target 2 ATR, 24 hours. |
| `trend_hold` | The side of the 4h trend, held for days: at market, stop 3 ATR, target 9 ATR, 240 hours, out when the 4h trend turns. |

ATR = the average true range of the last 14 hours. The 4h trend is up when the 20-period average of 4-hour closes is above the 50-period one, down otherwise.

## The reading, fixed on 2026-11-30 before any result

- The record starts on 2026-11-30 00:00 UTC. The rules above do not change during the study; if one has to change, the record starts again from that day and this page says so.
- First reading: after 2027-01-31, with at least 100 closed trades in each swarm account.
- Measured on trades opened since the start, in R (result divided by the risk taken at entry) and in net USDT, against every council account trading over the same days.
- **Does the council add something over code?** Yes for a council account only if its mean R per trade is above `swarm_equal`'s and the 95% bootstrap interval of the difference is above zero. If the swarm is above with the interval above zero, the swarm is better. Anything else: no difference shown yet.
- **Does the allocator help?** Yes if `swarm_alloc` ends above `swarm_equal` in net USDT and in mean R per unit of risk.

## Results so far

*Before the reading date: the samples are small and these numbers decide nothing yet.*

Trades opened since 2026-11-30, every account on the same days. Positions opened before the start do not count here: they are in the reference section below.

| account | closed trades | net result (USDT) | win rate | mean R per trade | difference vs `swarm_equal` (95% interval) | open now | open result now (USDT) |
|---|---|---|---|---|---|---|---|
| `swarm_equal` | 26 | -111.30 | 23% | -0.44 | - | 8 | +31.40 |
| `swarm_alloc` | 20 | -82.40 | 25% | -0.26 | -0.64 to +1.02 | 6 | +111.18 |
| `base_long` | 13 | -8.47 | 23% | -0.37 | -0.72 to +0.82 | 2 | -4.74 |
| `base_momentum` | 12 | -0.49 | 50% | -0.04 | -0.44 to +1.19 | 3 | +7.49 |
| `base_random` | 13 | -3.06 | 54% | -0.11 | -0.42 to +1.04 | 3 | +3.37 |
| `base_rr` | 0 | +0.00 | - | - | - | 0 | - |
| `base_trend` | 10 | +5.61 | 70% | +0.28 | -0.15 to +1.51 | 3 | +7.38 |
| `council` | 19 | +1.29 | 47% | +0.02 | -0.21 to +1.08 | 1 | +8.18 |
| `council_code` | 1 | -0.03 | 0% | -0.00 | - | 3 | +318.22 |
| `council_evolving` | 3 | +0.51 | 100% | +0.10 | - | 12 | +125.55 |
| `council_planner` | 2 | +3.50 | 50% | -0.72 | - | 0 | - |
| `council_rr` | 0 | +0.00 | - | - | - | 0 | - |
| `council_rules` | 11 | +9.71 | 82% | +0.40 | +0.15 to +1.47 | 3 | +7.20 |

### The swarm's trades by strategy

| strategy | `swarm_equal` trades | mean R | `swarm_alloc` trades | net USDT in `swarm_alloc` |
|---|---|---|---|---|
| `pullback` | 10 | -0.18 | 10 | -24.36 |
| `fade_with_trend` | 4 | -0.31 | 4 | -5.78 |
| `capitulation` | 1 | -1.06 | 0 | +0.00 |
| `breakout` | 1 | -1.06 | 1 | -11.60 |
| `range_revert` | 5 | -1.01 | 0 | +0.00 |
| `trend_hold` | 5 | -0.24 | 5 | -40.67 |

## Reference: the council over its whole current test period (since 2026-11-05)

Not part of the comparison, which only counts trades opened since 2026-11-30. Shown so that positions the council opened before the study, and still holds, are not hidden. Open results move with the price and are not counted until the position closes.

| account | closed trades | net result (USDT) | mean R per trade | open now | open result now (USDT) |
|---|---|---|---|---|---|
| `base_long` | 129 | -94.64 | -0.32 | 2 | -4.74 |
| `base_momentum` | 120 | -11.36 | -0.09 | 3 | +7.49 |
| `base_random` | 124 | -13.92 | -0.08 | 3 | +3.37 |
| `base_rr` | 9 | -42.48 | -0.54 | 1 | +25.67 |
| `base_trend` | 60 | +10.70 | +0.12 | 3 | +7.38 |
| `council` | 209 | -70.32 | -0.10 | 3 | +28.32 |
| `council_code` | 5 | -59.96 | -0.40 | 3 | +318.22 |
| `council_evolving` | 125 | +46.80 | +0.02 | 27 | +213.56 |
| `council_planner` | 12 | +17.68 | +0.17 | 0 | - |
| `council_rr` | 6 | -48.04 | -0.82 | 2 | +53.32 |
| `council_rules` | 103 | +33.46 | +0.14 | 3 | +7.20 |

## Before the start: a test that is not evidence

The same rules simulated over the 100 days before 2026-11-30. The strategies were written after looking at those days, so this only shows the code runs as intended; it is never counted.

| strategy | trades | mean R |
|---|---|---|
| `pullback` | 223 | -0.09 |
| `fade_with_trend` | 149 | -0.02 |
| `capitulation` | 84 | +0.05 |
| `breakout` | 80 | +0.20 |
| `range_revert` | 157 | -0.32 |
| `trend_hold` | 107 | +0.12 |
| equal weights | 800 | -0.05 |
| with the allocator | 243 funded | sum -10.15R |

These two accounts are kept out of the council's [results](../RESULTS.md) and of what the council learns from its own trades: they are measured here, apart.
