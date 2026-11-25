# Architecture

A map of the system: what runs, when, what each part may change, and how a change is judged. The flows
are drawn in [FLOW.md](FLOW.md); the rules of evidence are in [METHODOLOGY.md](METHODOLOGY.md).

## The loop

One process runs the council around the clock, on a five-minute tick:

| when | what happens |
|---|---|
| every 5 minutes | market data for BTC, ETH and SOL; every reader agent reads its data (code, no AI); open positions are managed on paper candle by candle (stops, targets, trailing, liquidation) |
| :00 every hour | the council meeting: theses, vote by family, Challenger agent, Manager agent, minutes |
| :20 and :40 | a status read: is each position still on plan? A thesis at risk calls an extraordinary meeting for that asset |
| any tick | a macro chain confirmed by markets, a strong chart pattern, a price shock, or three families agreeing on a flat asset call a meeting for that asset (at most one per asset per hour) |
| 00:00 UTC | the strategy committee: slow positions built over weeks, and the daily jobs (seal, reports, replays, the experiment judge, backup) |
| 01:00 UTC | the public research archive is refreshed and the daily cycle panel is computed (see [STUDIES.md](STUDIES.md)) |

A step that fails costs that step, not the hour: each one runs on its own, and a self-check reports any
loop that has not run on time.

## Agents

- **Reader agents** compute their readings in code: price structure on several timeframes, derivatives
  positioning (funding, open interest, liquidations, options), order-book liquidity zones, macro and
  cross-asset markets, flows, narrative. Agents that read the same kind of information form a **family**,
  and a family votes once.
- **Thesis agents** turn a reading into an argument with premises, a side, a horizon and the level that
  proves it wrong.
- **The Challenger agent** attacks the leading thesis. It can change the size; only objective data can
  block a trade.
- **The Manager agent** (an AI) rules on entries and open positions: approve, reduce, wait or reject; the
  mode (scalp, swing, position), the horizon and a grade. It reads the vote, the horizons of each
  timeframe, its own record by kind of decision, and what is at stake in money.
- **The Strategist agent** (an AI, once a day) proposes and retires slow theses: plans written before
  the price gets there, with entry levels, invalidation, targets and checkpoints measured by code.

## Books

A paper account holds up to four books side by side, each with its own risk budget:

| book | horizon | who opens it |
|---|---|---|
| board | hours to weeks | the hourly council |
| trend | days to weeks | code, on the side of the visible weekly and daily trend |
| core | weeks to months | the strategy committee, in tranches |
| theses | weeks | the Strategist agent's written plans |

Hard rules in code always win over any agent: one board position per asset, never average down, stops
only tighten, leverage follows from the stop and never puts the liquidation price before it.

## Accounts

Every account starts with 1,000 virtual USDT and reads the same data:

- **the frozen council**: rules sealed at the start of the test period;
- **the learning council**: the same council, plus experiments (below);
- **twin learning accounts**: the learning account's settings with a Manager agent from a different AI,
  to compare which AI manages positions best;
- **controls with no AI**: always long, 24-hour momentum, scheduled buying, a coin flip, the visible
  trend, the council's vote traded without a Manager agent.

## Sealed rules

The frozen account's code is hashed file by file into a seal, and every change to it is a new link in a
hash chain with a written reason ([audit/seals.jsonl](../audit/seals.jsonl)). A change that would
alter a vote or a risk rule of the frozen account waits for the next test period and its
pre-registration.

## Experiments

The learning account changes through **levers**: named settings with bounds, such as how exits work,
how risk follows the grade, or which data the Manager agent reads. Each experiment states a hypothesis,
an objective and its evidence before it starts, and runs one lever at a time. It is judged in one of two
ways:

- **by R**: the trades it changed against the frozen account's trades over the same period, minus the
  lead the learning account already had before it began;
- **by money**: a size or risk lever, reviewed by people after three weeks, since R ignores size.

Every experiment, stopped or running, is listed with its result in [LOOP-REPORT.md](../LOOP-REPORT.md),
and the history is in the [experiment log](EXPERIMENT-LOG.md).

## Research

Studies run apart from the trading loop, on years of public data where each value is stamped with the
moment it became public, so a study never reads the future. Their code is published in
[research/](../research/README.md); what they found is in [STUDIES.md](STUDIES.md). A study's output
reaches an agent only through an experiment, as data, never as an order.

## Review and publication

- AI reviewers criticise the code and the results twice a day; a second layer checks each critique
  against the data before anything is built.
- Every change runs the full test suite and a publication gate that blocks credentials, personal data
  and private notes.
- The public repository is built apart, from an explicit list of files, and nothing is pushed without
  the project owner's approval of that exact version.
