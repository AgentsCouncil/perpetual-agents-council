# Side study: a code-only strategy swarm

Generated 2026-12-16 21:52 UTC. Paper trading, virtual money. **This is a side study, not the council.**

**Ended on 2026-12-16.** The founder switched the swarm off as an ineffective experiment: both accounts lost money. Their open positions were closed that day at the market price; the numbers below are final.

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
| `swarm_equal` | 194 | -286.08 | 32% | -0.15 | - | 0 | - |
| `swarm_alloc` | 106 | -158.69 | 28% | -0.14 | -0.32 to +0.33 | 0 | - |
| `base_dca` | 0 | +0.00 | - | - | - | 1 | -3.68 |
| `base_long` | 65 | -40.83 | 34% | -0.34 | -0.47 to +0.08 | 3 | +3.14 |
| `base_momentum` | 60 | +10.90 | 53% | +0.09 | -0.04 to +0.55 | 3 | -2.08 |
| `base_random` | 63 | +0.37 | 49% | +0.01 | -0.14 to +0.48 | 3 | +1.04 |
| `base_rr` | 0 | +0.00 | - | - | - | 0 | - |
| `base_trend` | 60 | +23.34 | 58% | +0.20 | +0.06 to +0.65 | 3 | -2.13 |
| `council` | 122 | -14.49 | 43% | -0.04 | -0.11 to +0.34 | 1 | -0.39 |
| `council_code` | 11 | +485.50 | 64% | +1.37 | +0.49 to +2.60 | 2 | +100.07 |
| `council_evolving` | 35 | -4.47 | 34% | -0.10 | -0.32 to +0.50 | 12 | +334.96 |
| `council_planner` | 13 | -0.53 | 54% | -0.20 | -0.59 to +0.43 | 0 | - |
| `council_rr` | 0 | +0.00 | - | - | - | 0 | - |
| `council_rules` | 51 | +35.34 | 67% | +0.32 | +0.18 to +0.77 | 3 | +1.91 |

### The swarm's trades by strategy

| strategy | `swarm_equal` trades | mean R | `swarm_alloc` trades | net USDT in `swarm_alloc` |
|---|---|---|---|---|
| `pullback` | 45 | -0.06 | 39 | -85.36 |
| `fade_with_trend` | 30 | -0.47 | 7 | -13.98 |
| `capitulation` | 23 | -0.11 | 4 | +25.09 |
| `breakout` | 20 | -0.23 | 20 | -48.99 |
| `range_revert` | 40 | -0.18 | 0 | +0.00 |
| `trend_hold` | 36 | +0.04 | 36 | -35.46 |

## Reference: the council over its whole current test period (since 2026-11-05)

Not part of the comparison, which only counts trades opened since 2026-11-30. Shown so that positions the council opened before the study, and still holds, are not hidden. Open results move with the price and are not counted until the position closes.

| account | closed trades | net result (USDT) | mean R per trade | open now | open result now (USDT) |
|---|---|---|---|---|---|
| `alt_code` | 1 | -5.04 | -1.01 | 6 | +0.00 |
| `alt_council` | 21 | -2.40 | -0.02 | 5 | +0.00 |
| `base_dca` | 0 | +0.00 | - | 1 | -3.68 |
| `base_long` | 181 | -126.99 | -0.32 | 3 | +3.14 |
| `base_momentum` | 168 | +0.03 | -0.03 | 3 | -2.08 |
| `base_random` | 174 | -10.49 | -0.05 | 3 | +1.04 |
| `base_rr` | 10 | -5.79 | -0.10 | 0 | - |
| `base_trend` | 110 | +28.43 | +0.15 | 3 | -2.13 |
| `council` | 312 | -86.11 | -0.09 | 3 | +30.78 |
| `council_code` | 15 | +425.57 | +0.87 | 2 | +100.07 |
| `council_evolving` | 169 | +91.73 | -0.00 | 15 | +388.01 |
| `council_planner` | 23 | +13.66 | +0.04 | 0 | - |
| `council_rr` | 8 | +9.14 | +0.14 | 0 | - |
| `council_rules` | 143 | +59.09 | +0.18 | 3 | +1.91 |

## Before the start: a test that is not evidence

The same rules simulated over the 100 days before 2026-11-30. The strategies were written after looking at those days, so this only shows the code runs as intended; it is never counted.

| strategy | trades | mean R |
|---|---|---|
| `pullback` | 191 | -0.05 |
| `fade_with_trend` | 120 | +0.03 |
| `capitulation` | 79 | +0.02 |
| `breakout` | 73 | +0.24 |
| `range_revert` | 131 | -0.24 |
| `trend_hold` | 97 | +0.19 |
| equal weights | 691 | +0.00 |
| with the allocator | 236 funded | sum +50.20R |

These two accounts are kept out of the council's [results](../RESULTS.md) and of what the council learns from its own trades: they are measured here, apart.
