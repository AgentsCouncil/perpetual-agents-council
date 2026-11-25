# Methodology

## The question

Can a board of AI agents, trading BTC, ETH and SOL perpetual futures with explicit risk rules, make
money **net of costs**, beat simple baselines that use the same execution engine, and **get better
over time** by learning only from its own forward record?

Every part of that sentence is tested separately, because each can fail on its own:

| claim | how it is tested |
|---|---|
| makes money | mean daily realized PnL > 0 (paired bootstrap over days, one-sided, alpha 0.05) |
| beats simple baselines | mean of [council − best baseline of the same day] > 0, same test |
| gets better by learning | an evolving copy of the board vs an identical frozen copy, same theses |
| decisions are grounded, not lucky | per-trade results in R, proficiency of each reader, grounding report |

## Design

**Paper trading on live data.** Prices, order books, funding, open interest, options and on-chain
data are read live from public sources. Orders are simulated on the candles, with taker fees on
both sides, 2 bps lost on every market fill, a stop past the candle's open filled at the open, the
funding that really settled, and liquidation modelled.

**Arms.** Independent paper accounts of 1,000 USDT, fed by the same market data:

- `council`: the board with frozen rules;
- `council_evolving`: the same board, whose vote weights, mutes, playbook and track-record brief
  adapt daily from its own forward results (rules fixed in the pre-registration);
- `base_long` (always long), `base_momentum` (direction of the last 24 h), `base_dca` (scheduled
  buying), `base_random`, `base_trend` and `council_rules` (the vote with no Manager agent): no AI in
  the decision, same stop/target engine. A board that cannot beat these is not useful.

How the parts fit together: [ARCHITECTURE.md](ARCHITECTURE.md). Research on the cycle and liquidity:
[STUDIES.md](STUDIES.md).

**The board.** Every hour each reader agent either states a thesis (side, conviction, probability,
premises with numbers, invalidation, horizon) or abstains. Readers vote **by family** (price
structure, positioning, macro/cross-asset, narrative) so that agents reading the same information
count once. A Challenger agent attacks the leading thesis; a Manager agent rules under a written checklist.
Hard rules in code bound the Manager agent: one position per asset, never average down, add only to a
winner, stops only tighten. Every meeting produces minutes (`public/minutes/`).

**Observers.** New readers start as observers: they are recorded and scored at every tick but never
vote. An observer earns a vote only at an epoch boundary, if its measured proficiency survives the
false discovery correction.

## Epochs and pre-registration

Any change to code or rules that could change a ruling starts a new **epoch**. Before an epoch
starts, its rules, hypotheses, tests and minimum duration are written in a pre-registration file and
committed (`public/PRE-REGISTRATION-E*.md`). Results are only compared **within** an epoch. Every
thesis, meeting and position stores its epoch and the git hash of the code that produced it.
Changes that do not touch rulings (measurement, reporting) are allowed inside an epoch and are
logged in the epoch's "Changes" section with their date.

## Measurement

Hit rate alone is a weak and misleading score (a permanent bull looks skilled in a rising market).
The study measures several layers:

1. **Money, in risk units.** Each closed trade's PnL divided by the risk taken at entry (R).
   Expectancy in R, profit factor, MFE capture (how much of the favourable move was kept), exit
   reasons. See [`public/RESULTS.md`](../RESULTS.md).
2. **Theses.** Brier score with Murphy's decomposition (reliability vs resolution), so a reader is
   judged on how well its probabilities separate outcomes, not only on its side.
3. **Proficiency of each reader.** Spearman information coefficient (IC) of its signed reading with
   the next 4 h and 24 h returns, scaled by each symbol's volatility; magnitude IC (does it speak
   before big moves?); IC by market regime; raw features tested against returns with a
   Benjamini-Hochberg correction. Overlapping horizons are counted as fewer independent samples
   (n_eff) and ICs are shrunk toward zero when n_eff is small.
4. **Grounding.** When flow (whales, top traders, the US spot premium) takes a side, was it backed
   by the technical readers at the same moment, and what was each case worth? The hypothesis is that
   flow backed by price structure pays and flow without it does not (it may be a stop hunt).
5. **Analysts.** Calls extracted from videos and essays are entered at publish time and resolved
   forward. Skill is the excess hit rate over an analyst who always says LONG at the same horizon.

## What counts as evidence

- Only forward results: nothing is backtested into the record.
- A minimum duration per epoch (E5: 8 weeks and 200 trades), no early stopping on a good streak.
- Small samples are labelled as such in every report. Under roughly 30 trades per arm, or fewer than
  8 independent samples for an IC, numbers are reported but not interpreted.
- The number of variants tried is public: one per epoch for the frozen account, and every experiment
  of the learning account with its result, so readers can discount the best result for multiple
  testing (deflated Sharpe ratio).

## Limitations

- **Paper fills.** A fixed 2 bps of slippage, no partial fills, no exchange outages. Results will be
  worse live.
- **Paper risk.** The frozen account risks 0.5-2% of a 1,000 USDT balance per trade; the learning
  account tests up to 10% as an experiment. The unit that compares methods is R; money shows what size
  does to it.
- **Short history.** Early epochs lasted about one day each while structural bugs were being found.
  Their results are reported but carry no statistical weight.
- **Free data.** Some sources fail or rate-limit; a reader whose source failed abstains and the
  abstention is recorded.
- **LLM non-determinism.** The same inputs can produce different rulings; minutes record what was
  actually decided.
