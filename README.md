# Perpetual Agents Council

A council of AI agents that researches, debates and manages positions in crypto perpetual futures.

> **Paper trading only.** No real money is at risk, and this project is **not profitable yet**. Nothing
> here is financial advice, an offer or a solicitation ([disclaimer](docs/DISCLAIMER.md)).

## The goal

Build a council of agents that trades perpetual futures profitably with real capital, and prove it in
public, step by step, before any real money is involved.

| phase | what happens | status |
|---|---|---|
| 1. Paper trading | Test and tune the council with virtual money, against simple baselines | **Now** |
| 2. Small capital | Trade a small real account with the rules that survived phase 1 | Not started |
| 3. Expansion | Scale only what real results support | Not started |

Details and the criteria for moving on: [ROADMAP.md](ROADMAP.md).

## Where we are

Latest results of the current test period (epoch E5), generated 2026-11-21 17:32 UTC. Each account started
with 1,000 virtual USDT.

| account | closed trades | net result (USDT) | return | win rate | expected result per trade (R) |
|---|---|---|---|---|---|
| `council` | 135 | -66.06 | -6.61% | 34% | -0.15 |
| `council_evolving` | 92 | +129.23 | +12.92% | 47% | +0.06 |
| `council_rr` | 2 | -20.64 | -2.06% | 0% | -1.04 |
| `council_rules` | 62 | +40.93 | +4.09% | 68% | +0.30 |
| `base_long` | 81 | -94.98 | -9.50% | 26% | -0.50 |
| `base_momentum` | 68 | +22.18 | +2.22% | 50% | +0.10 |
| `base_random` | 75 | -10.51 | -1.05% | 47% | -0.10 |
| `base_rr` | 7 | -43.72 | -4.37% | 14% | -0.71 |
| `base_trend` | 20 | +10.02 | +1.00% | 70% | +0.32 |

**How to read this:** `council_evolving` leads every simple baseline in net result (+129.23 USDT against +40.93 for `council_rules`), but not in expected result per trade: `base_trend` has +0.32R, the best council account +0.06R; `council` is at -66.06 USDT. The samples are still far too small to mean anything: a test period
needs at least 150 trades per account before we draw conclusions, and a lead of a few days can vanish in one bad
week. We publish every number, good or bad, on purpose: the point of this phase is to find out what does not work.

Full numbers, losing trades included: [RESULTS.md](RESULTS.md).
What the system changed on its own, and what people changed: [LOOP-REPORT.md](LOOP-REPORT.md).

## How it works

Every hour the council meets. Agents read market data and either present a thesis or abstain:

1. **Data agents** read price structure, derivatives positioning, macro and cross-asset markets, and
   narrative. Numbers are computed by code, not guessed.
2. **Thesis agents** turn each reading into an argument with premises and an invalidation point.
3. **The vote** counts by family of agents, so that several agents repeating one idea count once.
4. **The Challenger agent** attacks the leading thesis.
5. **The Manager agent** rules: what to open, adjust, close or leave alone.
6. **Hard rules in code** always win: one position per asset, never average down, stops only tighten.

The same council runs as two accounts: one with frozen rules, one that learns from its own record. Both
are compared with accounts that use no AI at all, like always long or following 24-hour momentum.

| account | what it is |
|---|---|
| `council` | The council with frozen rules |
| `council_evolving` | The same council, learning from its own record |
| `council_rr` | The council with entries filtered by reward and risk |
| `base_long` | Baseline: always long |
| `base_momentum` | Baseline: follows the 24-hour trend |
| `base_dca` | Baseline: buys on a fixed weekly schedule |
| `base_rr` | Baseline: the reward and risk filter with no council |
| `council_rules` | Baseline: the frozen council's vote traded as it is, with no Manager agent |
| `base_random` | Baseline: a coin flip each hour |
| `base_trend` | Baseline: the side of the visible 4-hour, daily and weekly trend, nothing else |

More: [methodology](docs/METHODOLOGY.md) · [risk rules](docs/RISK.md) · [flow](docs/FLOW.md) ·
[sources and inspiration](docs/BIBLIOGRAPHY.md).

PnL day by day: [PNL.md](PNL.md).

## Agent autonomy

The direction of the project is a council that runs itself: agents that research, decide, review their
own work, find their own mistakes and improve their own code, inside limits they cannot change. What
agents already do alone, what still needs a person, and the next steps: [AUTONOMY.md](AUTONOMY.md).

## How it evolves

The project improves in loops, and every loop leaves a public trace:

- **Daily journal:** what changed in the code, the day's trades, which errors we found and how we solved
  them: [journal/](journal/README.md).
- **Test periods (epochs):** the rules are written down before a period starts and stay frozen during it,
  so results cannot be explained away afterwards. See pre-registrations/.
- **Experiment log:** what each period tried, what failed and what changed:
  [docs/EXPERIMENT-LOG.md](docs/EXPERIMENT-LOG.md).
- **Continuous review:** AI reviewers criticize the code and results twice a day, a second layer checks
  those critiques against the data, and accepted changes wait for the next test period if they would
  touch a vote or a risk rule.

## Can I check this?

Partly, today. See [VERIFY.md](VERIFY.md) for what is verifiable now and what is not yet.

---

Not financial advice. Paper results ignore some real-world costs and are expected to be better than live
results.
