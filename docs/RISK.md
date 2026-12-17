# Risk

Crypto is volatile. Volatility is not something to avoid; it is the raw material. A strategy makes
money in this market only if its losses are small and bounded and some of its gains are large. This
page describes how risk is measured, how it is used today, and what the next design proposes.

## Principles

1. **Risk is measured in R.** One R is what a trade loses if its initial stop is hit. Every result is
   reported in R, so a method can be judged whatever size it was traded at.
2. **Edge and variance are different things.**
   - Edge comes from better selection, lower costs, and removing actions that lose value.
   - Leverage, size, pyramiding and Kelly only multiply whatever edge exists, including a negative
     one.

   Size goes up only after expectancy is measured to be positive.
3. **Every trade has a written invalidation.** The stop sits where the thesis is proven wrong, not at
   an arbitrary percentage.
4. **Reward must be reachable.** A target the price cannot reach within the trade's life is not
   reward. Reward-to-risk is judged with time included.
5. **Survival first, then growth.** Drawdown circuit breakers stop an arm before a bad streak becomes
   ruin, and every stop of an arm is published with a post-mortem.

## Current rules of the frozen account (epoch E5, pre-registered)

| rule | value |
|---|---|
| risk to the stop by grade | A 2%, B 1%, C 0.5% of the balance; A only on consensus with three families |
| leverage | never chosen: it follows from the stop, capped by mode (scalp 50x, swing 5x, position 3x), with the stop always inside the liquidation price |
| exits | the first target closes half and moves the stop to entry; stops only tighten |
| exposure | one board position per asset; correlated same-side positions shrink the size |
| fills | a stop past the candle's open fills at the open; every market fill loses 2 bps; funding is what really settled; liquidation is modelled |
| pause | no new positions after -15% in 24 hours |

## The learning account: risk as an experiment

Paper money exists to learn what a well-founded trade can carry, so the learning account tests far larger
risk than the frozen one, each change as an experiment with its evidence written first:

| lever | value |
|---|---|
| risk by grade | A 7.5%, B 5%, C 2.5% of the balance to the stop; never above 10%; halved while the account is 25% or more under its peak |
| one side of the board | at most 10% of the balance at risk on one side, all assets together (BTC, ETH and SOL stop together) |
| exits | no half at the first target: the stop goes to entry at +1.5R and then trails 2R behind the best price, for up to 7 days |
| account lock | from 2026-12-16, also on the code-only twin: when the open profit of the board's positions reaches 10% of the balance, their stops are raised until half of it is kept, the largest position in USDT first, each by at most 70% of its own open profit (60% for a coin after a volume climax). Stops never move back. Reviewed by code after 10 episodes |
| size by cycle phase | prepared, not started: a side that has not paid in this phase of a bear market opens at half or a quarter ([studies](STUDIES.md)) |

## What the data says so far

- In E2-E4 no trade reached its first target; exits came from epoch changes and horizons.
- In E5, a replay of the learning account's 96 board trades on 15-minute candles found the exits, not the
  entries, threw the result away: +0.04R a trade with half closed at the first target, +0.87R letting
  winners run. Ten percent of the trades made 62% of the result.
- Size multiplies whatever edge exists. From 1,000 USDT in the same replay, a flat 10% risk per trade ended
  at 716 after a 63% fall, because the three assets stop together; risk by grade ended at 1,637 with a 23%
  fall.
- The exit replay of the earlier epochs and the reward/risk account
  (`council_rr`) keep measuring the same questions on their own.

## How many trades a claim needs

A trend-following design has a per-trade spread of about 1.5R. To show an expectancy of +0.3R per
trade (one-sided, 5% significance, 80% power) takes about 155 trades; +0.2R takes about 350. At one
or two selective trades per day across three assets, that is three to five months. Until then, the
results page shows direction, not proof.
