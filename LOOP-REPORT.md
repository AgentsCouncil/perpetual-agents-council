# Loop report

Written by code from the trading database as of 2026-12-15, covering the last 30 days. Paper trading: no real money is at stake, and nothing here is a track record.

This page separates what the system changed **on its own** from what **people** changed, and shows whether the changes helped. The loop changes settings inside bounds fixed in advance; it does not write or ship code. Code is changed by people working with an AI assistant, and every change to the control account's code is sealed with a written reason: a test fails while the code and the last seal differ, so no such change goes live unnoticed.

## In short

- Changes made by the loop on its own: **71**.
- Decisions made by people: **105** (experiments started or stopped by hand, and changes to the control account's code), plus **122** code changes shipped (improvements and fixes).
- Experiments started by the loop: **1** of 23. Most experiments are still started by people: this is the step the loop has yet to earn.

## What the loop changed on its own

| what | how many | what it means |
|---|---|---|
| New versions of the learning account's reader weights | 30 | Once a day each reader is weighed again by its own record: right more often, more weight. |
| Readers muted or brought back | 17 | A reader no better than chance on enough cases leaves the vote, and comes back when its record recovers. |
| Experiments judged by code | 11 | At the end of its sample an experiment is kept if it beat the control account and undone if it lost; no person decides. |
| Experiments started by the loop | 1 | The market audit starts one when a finding stays open for two days. |
| Experiments the loop proposed and the bounds refused | 0 | Outside the limits set in advance, so not started. |
| Playbook updates | 21 | Lessons from closed trades consolidated into rules the learning account reads. |
| Health alerts | 8 | The self check found something stopped or repeating and said so. |
| Market audit findings | 72 | Days on which the audit flagged money left on the table, fee drag or flows against a position. |
| Improvement proposals written by the self review | 41 | 18 expired, 13 rejected, 7 deferred, 3 resolved. A proposal expires when its evidence no longer holds. |

Readers muted or brought back:

| day | reader | change |
|---|---|---|
| 2026-11-18 | price | muted |
| 2026-11-18 | tech equities | back in the vote |
| 2026-11-26 | price | back in the vote |
| 2026-11-26 | squeeze | muted |
| 2026-11-27 | tech equities | muted |
| 2026-11-30 | price | muted |
| 2026-12-01 | leverage | back in the vote |
| 2026-12-01 | tech equities | back in the vote |
| 2026-12-02 | price | back in the vote |
| 2026-12-04 | tech equities | muted |
| 2026-12-05 | leverage | muted |
| 2026-12-08 | derivatives | back in the vote |
| 2026-12-09 | derivatives | muted |
| 2026-12-10 | derivatives | back in the vote |
| 2026-12-11 | derivatives | muted |
| 2026-12-14 | macro chain | muted |
| 2026-12-15 | macro chain | back in the vote |

## Experiments: what changed and whether it helped

Each experiment changes one setting of the learning account only, with a hypothesis, a sample size and a loss limit fixed at its start. The control account never sees them. Results are in R: profit or loss divided by the risk taken at entry, after costs.

| # | change | setting | started | started by | state | judged by | result |
|---|---|---|---|---|---|---|---|
| 2 | the weight of the knowledge reader | `0` | 2026-11-10 | people | adopted | - | adopted without a judgment: no measure exists for this setting; it stays as the arm's baseline and is listed for ablation at the next epoch |
| 3 | how much evidence mutes a reader that is no better than chance | `25/0.90` | 2026-11-10 | people | adopted | - | adopted without a judgment: no measure exists for this setting; it stays as the arm's baseline and is listed for ablation at the next epoch |
| 4 | each reader weighed by how often its stated confidence came true | `on` | 2026-11-10 | people | adopted | - | adopted without a judgment: no measure exists for this setting; it stays as the arm's baseline and is listed for ablation at the next epoch |
| 6 | no entry against the hour of a large price shock | `on` | 2026-11-10 | people | promoted | code | 30 trades: +0.118R against -0.195R of the control account (+0.313R); ran beside 8 other experiments |
| 7 | how the Manager agent is asked to rule | `estimator` | 2026-11-10 | people | reverted | people, before its sample was in | - |
| 8 | stops placed beyond pools of liquidations | `on` | 2026-11-11 | people | promoted | code | 16 trades it changed: +0.076R against -0.117R of the control account (+0.192R); ran beside 6 other experiments |
| 9 | size and room set by how many independent signals agree | `on` | 2026-11-12 | people | promoted | code | 18 trades it changed: +0.213R against -0.095R of the control account (+0.309R); ran beside 7 other experiments |
| 12 | an early close needs evidence, not a feeling | `on` | 2026-11-13 | people | promoted | code | 33 trades: +0.265R against -0.082R of the control account (+0.346R); ran beside 6 other experiments |
| 13 | a vote on the trend's side opens small when the Manager only waits | `on` | 2026-11-13 | people | promoted | code | 16 trades it changed: +0.184R against -0.155R of the control account (+0.339R); ran beside 7 other experiments |
| 14 | each reader weighed by its record with and against the trend | `on` | 2026-11-13 | people | promoted | code | 30 trades: +0.277R against -0.085R of the control account (+0.361R); ran beside 5 other experiments |
| 15 | the options max-pain level counts only near price and expiry | `on` | 2026-11-13 | people | promoted | code | 30 trades: +0.277R against -0.085R of the control account (+0.361R); ran beside 4 other experiments |
| 17 | the least room a stop must have, in ATR | `2.0` | 2026-11-14 | the loop | promoted | code | 34 trades: +0.207R against -0.119R of the control account (+0.326R); ran beside 6 other experiments |
| 18 | targets no further than price measurably runs in the horizon | `on` | 2026-11-16 | people | reverted | code | 15 trades it changed: -0.180R against -0.073R of the control account (-0.107R); the arm led by +0.171R before it began, so the lever's own gap is -0.279R (shown only: started under the earlier rule); ran beside 8 other experiments |
| 19 | the trend book may enter while the weekly chart is still neutral | `neutral` | 2026-11-17 | people | adopted | - | adopted without a judgment: no measure exists for this setting; it stays as the arm's baseline and is listed for ablation at the next epoch |
| 20 | more margin in use, with a share kept for the positions held for days and weeks | `on` | 2026-11-17 | people | adopted | - | adopted without a judgment: no measure exists for this setting; it stays as the arm's baseline and is listed for ablation at the next epoch |
| 21 | a reason for caution that has rarely been right no longer stops a trade on the trend's side | `on` | 2026-11-18 | people | promoted | code | 33 trades: +0.300R against -0.026R of the control account (+0.326R); the arm led by +0.165R before it began, so the lever's own gap is +0.160R (shown only: started under the earlier rule); ran beside 12 other experiments |
| 22 | a trend position that has run in its favour takes one more leg, with its stop moved to the entry | `on` | 2026-11-18 | people | reverted | people, before its sample was in | - |
| 23 | more of the balance at risk in each position held with the trend for days and weeks | `2.0` | 2026-11-18 | people | reverted | people, before its sample was in | - |
| 24 | more of the balance at risk in each position held with the trend for days and weeks | `4.0` | 2026-11-18 | people | adopted | - | adopted without a judgment: no measure exists for this setting; it stays as the arm's baseline and is listed for ablation at the next epoch |
| 25 | a meaningful share of the balance in each board trade, instead of shrinks stacked to a few dollars | `4.0` | 2026-11-18 | people | reverted | people, before its sample was in | - |
| 26 | how the Manager agent is asked to rule | `director` | 2026-11-19 | people | promoted | code | 31 trades: +0.265R against +0.087R of the vote alone (+0.178R); ran beside 11 other experiments |
| 27 | when the side is right but the place is poor, wait for price at a region, like a resting limit order | `on` | 2026-11-21 | people | active | - | - |
| 28 | one ceiling for the open risk on one side, since BTC, ETH and SOL move together | `0.075` | 2026-11-21 | people | reverted | people, before its sample was in | - |
| 29 | no entry far from a pullback | `0.4` | 2026-11-22 | the loop | active | - | - |
| 30 | no BTC long while BTC lags the large alts over 30 days | `on` | 2026-11-23 | people | active | - | - |
| 31 | the Manager reads the costly patterns that repeat in its own trades | `on` | 2026-11-23 | people | active | - | - |
| 32 | a position closes when two 1h candles close past the level its own thesis named | `on` | 2026-11-23 | people | reverted | people, before its sample was in | - |
| 33 | a position closes when two 1h candles close past the level its own thesis named | `on` | 2026-11-23 | people | active | - | - |
| 34 | winners run: no half closed at the first target, the stop trails the best price | `on` | 2026-11-25 | people | active | - | - |
| 35 | the board's risk follows the grade: a real share of the balance on the best-founded trades | `7.5/5/2.5` | 2026-11-25 | people | active | - | - |
| 36 | one ceiling for the open risk on one side, since BTC, ETH and SOL move together | `0.10` | 2026-11-25 | people | active | - | - |
| 37 | the Manager reads BTC's place in its four-year cycle, measured from public data | `on` | 2026-11-25 | people | active | - | - |
| 38 | with the daily trend, the Manager agent does not close by hand: the stop, the targets, the horizon or the vote turning end the trade | `on` | 2026-11-27 | people | active | - | - |
| 39 | no new trade against the daily trend | `on` | 2026-11-27 | people | active | - | - |
| 40 | a trade in profit and on the 4h trend's side at its horizon runs 48 hours more, once, its stop at breakeven or better | `on` | 2026-11-30 | people | active | - | - |

Experiments run side by side, so a result is shared with the others that ran at the same time; each one is judged on the trades it changed where that can be told apart.

## The accounts, week by week

Mean R per closed trade, with the number of trades. The learning account should pull ahead of the control account if the changes help; the baselines show what the market gave anyone.

| account | 2026-W46 | 2026-W47 | 2026-W48 | 2026-W49 | 2026-W50 | 2026-W51 |
|---|---|---|---|---|---|---|
| learning account (`council_evolving`) | -0.00 (1) | +0.12 (26) | -0.17 (11) | +1.49 (5) | -0.02 (6) | - |
| control account (`council`) | -0.16 (4) | -0.09 (62) | -0.04 (44) | +0.06 (46) | -0.09 (49) | +0.01 (15) |
| vote alone, no Manager agent (`council_rules`) | +0.89 (2) | +0.23 (25) | -0.32 (26) | +0.51 (24) | +0.11 (18) | +0.82 (5) |
| trend follower (`base_trend`) | - | +0.27 (23) | -0.07 (25) | +0.38 (26) | -0.07 (25) | +0.95 (5) |
| momentum rule (`base_momentum`) | -0.27 (2) | -0.04 (28) | -0.46 (34) | +0.22 (28) | -0.11 (23) | +0.20 (6) |
| random side (`base_random`) | +0.48 (2) | -0.16 (27) | -0.07 (32) | +0.09 (28) | -0.09 (24) | -0.23 (7) |
| always long (`base_long`) | +0.81 (1) | -0.35 (28) | +0.06 (30) | -0.42 (29) | -0.03 (23) | -0.92 (9) |

## What people changed

- Experiments started by people: 22; stopped by people before their sample was in: 6.
- Changes to the control account's code, each sealed with a written reason: 77, on 25 days.
- Code changes shipped per week: 2026-W47: 35, 2026-W48: 30, 2026-W49: 30, 2026-W50: 23, 2026-W51: 4.

## The loops that run on their own

| loop | every | may change by itself | running |
|---|---|---|---|
| tick | 5 min | paper exits | yes |
| board | 1 h | positions of every arm | yes |
| whales | 1 h | nothing | yes |
| peers | 12 h | nothing | yes |
| liquidity | 1 h | the learning arm's stop, with liq_stop on | yes |
| committee | 24 h | core positions | yes |
| close value | 24 h | nothing | yes |
| market audit | 24 h | starts a bounded experiment when a finding stays open two days | yes |
| evolve | 24 h | reader weights and mutes of the learning arm | yes |
| critic | 12 h | nothing | yes |
| report | 24 h | nothing | yes |
| diary | 24 h | nothing | yes |
| selfreview | 24 h | the proposal queue | yes |
| objectives | 24 h | nothing | yes |
| backup | 24 h | nothing | yes |

## What the loop cannot do yet

- Write or ship code. A person reviews and ships every code change.
- Change the control account, a hard risk limit, or the bounds of its own experiments.
- Start most experiments: today people still start the majority, from evidence the loop collects.
- Decide what is published. A person approves every version of this repository.
