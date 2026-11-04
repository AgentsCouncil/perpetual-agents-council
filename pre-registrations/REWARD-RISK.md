# Pre-registration: reward/risk arms (`council_rr`, `base_rr`)

Written 2026-11-03, before either arm placed a trade. Decision record: an earlier decision in
docs/DECISIONS.md. Code: `council/rr.py`; exits in `council/paper.py`.

## Question

The frozen council loses on its entries, not its exits: no E4 trade reached its first target, and
the mean exit was about −0.1R. Does the same board vote make money when it is only allowed to trade
setups whose structure offers at least 2.5R, held on a trailing exit instead of fixed targets and a
horizon?

## Arms

Both arms are paper accounts of 1,000 USDT and run inside epoch E4 next to the existing arms. They
change nothing in the frozen or the evolving arm.

| | `council_rr` | `base_rr` (baseline) |
|---|---|---|
| side | the frozen arm's vote at the hourly board, consensus or majority only | price vs 24 h ago (momentum) |
| backing | the price-structure family must vote for the same side | none |
| everything below | same | same |

## Rules (fixed for the life of the arms)

- **Entry gate:**
  - the stop sits behind the last 12-bar 4h swing when that is 1 to 2.5 ATR(4h) away, else at 1.5 ATR;
  - the target is the nearest opposing swing among the last 60 4h bars (a swing is a bar beyond 5
    bars on each side);
  - net reward/risk after fees must be ≥ 2.5;
  - no structure ahead means no trade.
- **Regime:** no entry in the event regime (risk multiplier 0).
- **Size and caps:**
  - size is 1% of the arm's balance at risk to the stop, at most 5x leverage;
  - total open risk is at most 3%, and a stop past breakeven counts as zero;
  - one position per asset.
- **Exits:**
  - once the best excursion reaches +1.5R, the stop moves to breakeven and then trails 3 ATR(4h)
    behind the best price;
  - if +0.5R has not been reached after 48 h, the position closes (time stop);
  - every position closes after 10 days at most.
  - There are no partial targets and no Manager agent: nothing discretionary touches these positions.
- **Circuit breakers:** a −6% drawdown from the peak halves the risk; −10% stops new entries (kill).

## What is measured

- **Per trade:**
  - R at exit (exit vs entry, over the initial stop distance);
  - MAE and MFE in R;
  - holding time;
  - close reason.
- **Per arm:** expectancy in R, win rate, profit factor, maximum drawdown.

## Hypotheses (one-sided)

- **H-RR1:** expectancy of `council_rr` > 0R after fees.
- **H-RR2:** expectancy of `council_rr` > expectancy of `base_rr`, which isolates the board's
  contribution from the gate's and the exits'.
- **H-RR3:** expectancy of `council_rr` > the frozen arm's expectancy over the same period.

## Reviews and kill criteria

- **Review at 60 trades:** kill if `council_rr`'s expectancy is ≤ the frozen arm's over the same
  period.
- **Review at 40 trades:** kill if the median MFE is < 1R; in that case the gate is not finding room
  to run.
- **Any time:** kill on a drawdown of −10%.
- **Claims:** none before 150 trades. A +0.3R expectancy needs about 155 trades to be told apart
  from zero (RISK.md); fewer than that is reported as direction, not evidence.

## Prior from history, measured before the first trade

The entry gate's premise is that a setup with room to the next structure runs further than chance. The
premise was tested on the gate's own rule-built brackets over the last 1,000 4h bars of BTC, ETH and SOL
(about 5.5 months). The test checked which level was touched first within 72 h, with the worst case
when both fell in one bar. Under a random walk the target comes first with probability 1/(1+RR).

| reward/risk | side | brackets | target first | random walk | mean, at the target |
|---|---|---|---|---|---|
| ≥ 2.5 | LONG | 130 | 20.0% | 22.9% | −0.20R |
| ≥ 2.5 | SHORT | 285 | 9.8% | 21.8% | −0.59R |
| 1–2.5 | LONG | 703 | 40.4% | 39.9% | +0.04R |
| 1–2.5 | SHORT | 658 | 35.9% | 39.5% | −0.08R |

Structure targets were reached less often than chance, and shorts into support far less. Swing levels
behave as barriers, not as targets.

The arm exits on a trail and not at the target, so this is a prior on the gate's premise, not a result
of the arm. It changes what to expect:
- the gate alone is expected to lose, and `base_rr` measures by how much;
- the main question becomes H-RR2: does the board's vote add enough to turn a losing gate positive?

The rules above are unchanged; changing them after seeing this table would be fitting to it. The live
`brackets` table repeats the measurement out of sample, from 2026-11-03 on.

## Deviations from an earlier decision, stated before the start

- No pyramiding and no Kelly sizing in this version: both need a record first.
- The Manager agent may not close these positions, even on a pre-written invalidation. Exits are fully
  mechanical, so the arm also costs no LLM calls.
- Breakouts with no structure ahead are not traded.
- Only one matching baseline (momentum). an earlier decision also named a long-only one; the existing
  `base_long` arm is there to compare with, on its own exits.
- The pivot width (5) was chosen on how often the gate opens over the last 63 days (about 10% of 4h
  bars per side), never on returns.
