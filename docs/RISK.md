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

## Current rules (epoch E4, pre-registered)

| rule | value |
|---|---|
| risk to the stop, consensus vote | 0.75% of the arm's balance |
| risk to the stop, majority vote | 0.40% (halved if the Manager agent approves at reduced size) |
| stop | 1.3–2.0 ATR by regime, or behind the last swing if 1.0–2.5 ATR away |
| targets | TP1 at 1R closes 50% and moves the stop to breakeven; TP2 at 2.4–3.5 ATR, scaled by conviction |
| minimum reward/risk | 1.3 on the final target, 1.0 on the partial-exit average |
| leverage | follows from the stop distance, capped at 5x |
| exposure | one position per asset; correlated same-side positions shrink the size |
| adds | only to a winner at ≥ 0.5R, at most 2, stop to the total's breakeven |
| daily circuit breaker | no new positions after −5% in 24 h |
| Manager agent | may hold, add, reduce, close or tighten a stop; stops only tighten |

## What the data says so far (25 board trades, pilot phase, not evidence)

- No trade reached TP1 in E2–E4.
- The mean exit was about −0.1R. Most positions were closed by epoch changes or their horizon
  before volatility could reach the targets.
- The exit replay runs the same entries under other exit rules:
  - **For the baselines (long),** epoch-end closes cut winners. Left alone, several would have made
    +0.45 to +0.57R.
  - **For the council (mostly short),** the Manager agent's tightened stops cut losses. With the original
    stop, most of those entries would have lost the full 1R.

  The council's problem so far is the side it took, not how it exited.

## Proposed next design (not active, needs approval and its own pre-registration)

Proposed as a new parallel arm, `council_rr`, fed by the same theses, so the frozen arm stays
comparable. It is described in DECISIONS.md. In short:

| component | proposal |
|---|---|
| entry gate | structural reward/risk ≥ 2.5 after fees; target at the nearest opposing structure; stop at technical invalidation |
| backing | the price-structure family must support the side; flow-only setups are logged, not traded |
| clock | no horizon close; time stop if not ≥ +0.5R after 48 h; maximum 10 days; positions survive epoch changes |
| exits | stop to breakeven at +1.5R, then trail 3 ATR(4h) behind the extreme |
| Manager agent | may close only when a pre-written, data-checkable invalidation fires |
| size | fixed 1% of equity to the stop; total open risk ≤ 3% |
| pyramiding | add 0.5R at +1R and +2R, only after the stop keeps total risk ≤ the initial 1R |
| circuit breakers | −6% from peak halves risk; −10% stops the arm and publishes a post-mortem |
| Kelly | not before 100 trades; then a quarter of Kelly on the lower confidence bound of expectancy |

Each component has its own kill criterion. Matching baselines (`base_long_rr`, `base_momentum_rr`)
run on the same exit engine, so "beating long-only" cannot be an artefact of exits.

## How many trades a claim needs

A trend-following design has a per-trade spread of about 1.5R. To show an expectancy of +0.3R per
trade (one-sided, 5% significance, 80% power) takes about 155 trades; +0.2R takes about 350. At one
or two selective trades per day across three assets, that is three to five months. Until then, the
results page shows direction, not proof.
