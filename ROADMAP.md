# Roadmap

The order matters: each phase has to earn the next one. Dates are not promised, because the results set
the pace.

## Phase 1: paper trading (now)

Virtual money, real market data, real fees and funding in the accounting.

What we are testing:

- Do the agents add information, or do they repeat the market's direction?
- Does debate between agents improve decisions compared with a simple vote?
- Does a council that learns beat one with frozen rules?
- Does any of this beat simple baselines after costs?

To leave this phase, all of this has to be true in a test period that was registered in advance:

- at least 150 trades per account, and never fewer than the period's own pre-registration sets (E5: 8 weeks and
  200 trades);
- the lower bound of the confidence interval of expected profit per trade is above zero, after costs;
- the result beats the simple baselines;
- the result does not depend on one lucky market regime.

### Where we are on the way

We publish the road, not only the destination. Today none of the exit conditions is met: no account
has yet the weeks and the trades its test period requires. `council_code` leads every simple baseline both in net result (+308.71 USDT) and in expected result per trade (`council_code`, +1.15R); `council_ai2` is at -117.09 USDT. The losses and the errors behind them stay in the record. What we do about it, in this order:

1. **Find our own errors first.** Every bad result is traced to a cause: a bug, a rule, a reading, or
   luck. Bugs are fixed in every account; a rule changes only in the learning account.
2. **Measure before a rule.** A new idea is first recorded next to each decision and judged on trades
   that came after it, separately for longs and shorts, against a random account.
3. **Cut what does not work.** A reader that adds nothing is shown as such; a study that finds noise is
   published as noise.
4. **Size by evidence.** Larger risk only for setups that earned it on out-of-sample trades.

The [journal](journal/README.md) records each step.

## Phase 2: small capital

The rules that survived phase 1 trade a small real account. Paper results ignore some frictions, so we
expect live results to be worse, and this phase exists to measure by how much. Losses here are limited
by the size of the account, and the account is chosen to be small enough for that to be acceptable.

## Phase 3: expansion

Capital grows only as far as real, verifiable results support it, with risk limits reviewed at each step.
