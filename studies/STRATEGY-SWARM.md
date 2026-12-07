# Side study: a code-only strategy swarm

Generated 2026-12-07 12:36 UTC. Paper trading, virtual money. **This is a side study, not the council.**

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
| `swarm_equal` | 89 | -223.78 | 26% | -0.26 | - | 10 | +47.32 |
| `swarm_alloc` | 56 | -2.09 | 30% | -0.01 | -0.25 to +0.76 | 4 | +10.48 |
| `base_long` | 28 | -17.98 | 29% | -0.38 | -0.54 to +0.32 | 3 | +1.84 |
| `base_momentum` | 27 | +16.39 | 63% | +0.30 | +0.08 to +1.03 | 3 | +2.54 |
| `base_random` | 28 | +6.26 | 57% | +0.12 | -0.08 to +0.83 | 3 | -1.18 |
| `base_rr` | 0 | +0.00 | - | - | - | 0 | - |
| `base_trend` | 26 | +16.08 | 65% | +0.33 | +0.10 to +1.06 | 3 | -0.98 |
| `council` | 49 | +7.40 | 47% | +0.04 | -0.05 to +0.66 | 1 | +4.57 |
| `council_code` | 5 | +368.64 | 80% | +2.47 | +1.16 to +4.23 | 2 | -19.98 |
| `council_evolving` | 22 | +17.82 | 36% | -0.12 | -0.45 to +0.85 | 12 | +86.98 |
| `council_planner` | 6 | -10.68 | 17% | -0.63 | -1.32 to +0.55 | 0 | - |
| `council_rr` | 0 | +0.00 | - | - | - | 0 | - |
| `council_rules` | 25 | +21.18 | 72% | +0.41 | +0.22 to +1.12 | 3 | +0.82 |

### The swarm's trades by strategy

| strategy | `swarm_equal` trades | mean R | `swarm_alloc` trades | net USDT in `swarm_alloc` |
|---|---|---|---|---|
| `pullback` | 19 | -0.11 | 19 | -38.31 |
| `fade_with_trend` | 10 | -0.76 | 7 | -13.98 |
| `capitulation` | 17 | -0.34 | 0 | +0.00 |
| `breakout` | 10 | +0.17 | 10 | +8.96 |
| `range_revert` | 13 | -1.05 | 0 | +0.00 |
| `trend_hold` | 20 | +0.21 | 20 | +41.23 |

## Reference: the council over its whole current test period (since 2026-11-05)

Not part of the comparison, which only counts trades opened since 2026-11-30. Shown so that positions the council opened before the study, and still holds, are not hidden. Open results move with the price and are not counted until the position closes.

| account | closed trades | net result (USDT) | mean R per trade | open now | open result now (USDT) |
|---|---|---|---|---|---|
| `alt_council` | 7 | -2.06 | -0.06 | 1 | +0.00 |
| `base_long` | 144 | -104.15 | -0.33 | 3 | +1.84 |
| `base_momentum` | 135 | +5.52 | -0.02 | 3 | +2.54 |
| `base_random` | 139 | -4.61 | -0.04 | 3 | -1.18 |
| `base_rr` | 10 | -5.79 | -0.10 | 0 | - |
| `base_trend` | 76 | +21.17 | +0.17 | 3 | -0.98 |
| `council` | 239 | -64.21 | -0.08 | 3 | +32.17 |
| `council_code` | 9 | +308.71 | +1.15 | 2 | -19.98 |
| `council_evolving` | 155 | +72.86 | -0.01 | 16 | +179.63 |
| `council_planner` | 16 | +3.50 | -0.02 | 0 | - |
| `council_rr` | 8 | +9.14 | +0.14 | 0 | - |
| `council_rules` | 117 | +44.93 | +0.17 | 3 | +0.82 |

## Before the start: a test that is not evidence

The same rules simulated over the 100 days before 2026-11-30. The strategies were written after looking at those days, so this only shows the code runs as intended; it is never counted.

| strategy | trades | mean R |
|---|---|---|
| `pullback` | 211 | -0.08 |
| `fade_with_trend` | 139 | -0.04 |
| `capitulation` | 83 | +0.06 |
| `breakout` | 79 | +0.22 |
| `range_revert` | 150 | -0.32 |
| `trend_hold` | 104 | +0.17 |
| equal weights | 766 | -0.04 |
| with the allocator | 227 funded | sum +43.86R |

These two accounts are kept out of the council's [results](../RESULTS.md) and of what the council learns from its own trades: they are measured here, apart.
