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

- at least 150 trades per account;
- the lower bound of the confidence interval of expected profit per trade is above zero, after costs;
- the result beats the simple baselines;
- the result does not depend on one lucky market regime.

## Phase 2: small capital

The rules that survived phase 1 trade a small real account. Paper results ignore some frictions, so we
expect live results to be worse, and this phase exists to measure by how much. Losses here are limited
by the size of the account, and the account is chosen to be small enough for that to be acceptable.

## Phase 3: expansion

Capital grows only as far as real, verifiable results support it, with risk limits reviewed at each step.
