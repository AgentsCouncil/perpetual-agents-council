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

Latest results of the current test period (epoch E5), generated 2026-12-16 21:52 UTC. Each account started
with 1,000 virtual USDT. `council_evolving` is the learning council, the core of the project: its row counts only
what its board meetings decided, the decisions published in the meeting minutes and on chain. The other accounts are
simultaneous experiments and baselines, run to find what could be adapted to it.

| account | closed trades | net result (USDT) | return | win rate | expected result per trade (R) |
|---|---|---|---|---|---|
| **`council_evolving` (the learning council)** | 110 | +171.51 | +17.15% | 46% | +0.08 |
| `council` | 312 | -86.11 | -8.61% | 39% | -0.09 |
| `council_ai3` | 7 | -37.28 | -3.73% | 43% | -0.05 |
| `council_code` | 15 | +425.57 | +42.56% | 47% | +0.87 |
| `council_ai2` | 15 | -117.09 | -11.71% | 13% | -0.38 |
| `council_planner` | 23 | +13.66 | +1.37% | 57% | +0.04 |
| `council_rr` | 8 | +9.14 | +0.91% | 38% | +0.14 |
| `council_rules` | 143 | +59.09 | +5.91% | 62% | +0.18 |
| `base_long` | 181 | -126.99 | -12.70% | 35% | -0.32 |
| `base_momentum` | 168 | +0.03 | +0.00% | 45% | -0.03 |
| `base_random` | 174 | -10.49 | -1.05% | 48% | -0.05 |
| `base_rr` | 10 | -5.79 | -0.58% | 40% | -0.10 |
| `base_trend` | 110 | +28.43 | +2.84% | 56% | +0.15 |

**Simultaneous experiments.** Strategies tested next to the learning council, outside its meetings, to find what could later be adapted to it. Until the next epoch they size their positions from the learning arm's capital; their results never enter `council_evolving`'s numbers.

| account | closed trades | net result (USDT) | return | win rate | expected result per trade (R) |
|---|---|---|---|---|---|
| `experiment_theses` (theses experiment) | 52 | -130.21 | -13.02% | 38% | -0.23 |
| `experiment_trend` (trend experiment) | 7 | +50.43 | +5.04% | 43% | +0.32 |

**How to read this:** `council_code` leads every simple baseline both in net result (+425.57 USDT) and in expected result per trade (`council_code`, +0.87R); `council_ai2` is at -117.09 USDT. The samples are still far too small to mean anything: the current
period's pre-registration reads its results only after 8 weeks and 200 trades, and a lead of a few days can vanish in
one bad week. We publish every number, good or bad, on purpose: the point of this phase is to find out what does not work.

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
| `council_evolving` | **The learning council, the main account:** the same council, learning from its own record |
| `experiment_theses`, `experiment_trend`, `experiment_core` | Simultaneous experiments next to the learning council, outside its meetings: the Strategist agent's theses, a weekly trend rule, a months-long campaign |
| `council_rr` | The council with entries filtered by reward and risk |
| `base_long` | Baseline: always long |
| `base_momentum` | Baseline: follows the 24-hour trend |
| `base_dca` | Baseline: buys on a fixed weekly schedule |
| `base_rr` | Baseline: the reward and risk filter with no council |
| `council_rules` | Baseline: the frozen council's vote traded as it is, with no Manager agent |
| `base_random` | Baseline: a coin flip each hour |
| `base_trend` | Baseline: the side of the visible 4-hour, daily and weekly trend, nothing else |
| `council_ai2`, `council_ai3` | Twins of the learning account, each with a different Manager agent; closed on 2026-11-27 after losing (no new trades, history kept) |
| `council_planner` | Twin of the learning account that trades only reversal signals, always with a resting order at a planned level, never at market |
| `council_code` | Twin of the learning account with no Manager agent: code rules on the vote, with the same filters and exits |

More: [architecture](docs/ARCHITECTURE.md) · [methodology](docs/METHODOLOGY.md) ·
[risk rules](docs/RISK.md) · [flow](docs/FLOW.md) · [sources and inspiration](docs/BIBLIOGRAPHY.md).

Research on BTC's cycle, global liquidity and the phases of a bear market, with the code to run it
again: [docs/STUDIES.md](docs/STUDIES.md) · [research/](research/README.md).

PnL day by day: [PNL.md](PNL.md).

What the fall of late 2026 taught us, with the numbers: [lessons from the drop](studies/LESSONS-FROM-THE-DROP.md),
and the [exit replay](studies/EXIT-REPLAY.md) that runs every day.

Side study, ended: [a code-only strategy swarm](studies/STRATEGY-SWARM.md) traded two paper accounts next to
the council, with no AI and no vote, to check whether the council's agents add anything over simple code.
Both accounts lost money, and it was switched off on 2026-12-16.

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
