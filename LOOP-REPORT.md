# Loop report

Written by code from the trading database as of 2026-11-21, covering the last 30 days. Paper trading: no real money is at stake, and nothing here is a track record.

This page separates what the system changed **on its own** from what **people** changed, and shows whether the changes helped. The loop changes settings inside bounds fixed in advance; it does not write or ship code. Code is changed by people working with an AI assistant, and every change to the control account's code is sealed with a written reason: a test fails while the code and the last seal differ, so no such change goes live unnoticed.

## In short

- Changes made by the loop on its own: **59**.
- Decisions made by people: **70** (experiments started or stopped by hand, and changes to the control account's code), plus **144** code changes shipped (improvements and fixes).
- Experiments started by the loop: **1** of 28. Most experiments are still started by people: this is the step the loop has yet to earn.

## What the loop changed on its own

| what | how many | what it means |
|---|---|---|
| New versions of the learning account's reader weights | 34 | Once a day each reader is weighed again by its own record: right more often, more weight. |
| Readers muted or brought back | 13 | A reader no better than chance on enough cases leaves the vote, and comes back when its record recovers. |
| Experiments judged by code | 7 | At the end of its sample an experiment is kept if it beat the control account and undone if it lost; no person decides. |
| Experiments started by the loop | 1 | The market audit starts one when a finding stays open for two days. |
| Experiments the loop proposed and the bounds refused | 0 | Outside the limits set in advance, so not started. |
| Playbook updates | 14 | Lessons from closed trades consolidated into rules the learning account reads. |
| Health alerts | 3 | The self check found something stopped or repeating and said so. |
| Market audit findings | 41 | Days on which the audit flagged money left on the table, fee drag or flows against a position. |
| Improvement proposals written by the self review | 31 | 13 expired, 9 pending, 3 deferred, 3 rejected, 3 resolved. A proposal expires when its evidence no longer holds. |

Readers muted or brought back:

| day | reader | change |
|---|---|---|
| 2026-11-05 | tech equities | muted |
| 2026-11-06 | tech equities | back in the vote |
| 2026-11-09 | chart | muted |
| 2026-11-09 | derivatives | muted |
| 2026-11-10 | crowd | muted |
| 2026-11-10 | knowledge | muted |
| 2026-11-11 | crowd | back in the vote |
| 2026-11-12 | price | muted |
| 2026-11-12 | tech equities | muted |
| 2026-11-13 | price | back in the vote |
| 2026-11-13 | leverage | muted |
| 2026-11-18 | price | muted |
| 2026-11-18 | tech equities | back in the vote |

## Experiments: what changed and whether it helped

Each experiment changes one setting of the learning account only, with a hypothesis, a sample size and a loss limit fixed at its start. The control account never sees them. Results are in R: profit or loss divided by the risk taken at entry, after costs.

| # | change | setting | started | started by | state | judged by | result |
|---|---|---|---|---|---|---|---|
| 1 | how the Manager agent is asked to rule | `learning` | 2026-11-10 | people | reverted | people, before its sample was in | - |
| 2 | the weight of the knowledge reader | `0` | 2026-11-10 | people | active | - | - |
| 3 | how much evidence mutes a reader that is no better than chance | `25/0.90` | 2026-11-10 | people | active | - | - |
| 4 | each reader weighed by how often its stated confidence came true | `on` | 2026-11-10 | people | active | - | - |
| 5 | a new prompt for the price reader | `price-14c1abc3` | 2026-11-10 | people | reverted | people, before its sample was in | - |
| 6 | no entry against the hour of a large price shock | `on` | 2026-11-10 | people | promoted | code | 30 trades: +0.118R against -0.195R of the control account (+0.313R); ran beside 8 other experiments |
| 7 | how the Manager agent is asked to rule | `estimator` | 2026-11-10 | people | reverted | people, before its sample was in | - |
| 8 | stops placed beyond pools of liquidations | `on` | 2026-11-11 | people | promoted | code | 16 trades it changed: +0.076R against -0.117R of the control account (+0.192R); ran beside 6 other experiments |
| 9 | size and room set by how many independent signals agree | `on` | 2026-11-12 | people | promoted | code | 18 trades it changed: +0.213R against -0.095R of the control account (+0.309R); ran beside 7 other experiments |
| 10 | a separate book that follows the trend | `on` | 2026-11-12 | people | active | - | - |
| 11 | the weight of the leverage reader | `0` | 2026-11-13 | people | reverted | people, before its sample was in | - |
| 12 | an early close needs evidence, not a feeling | `on` | 2026-11-13 | people | promoted | code | 33 trades: +0.265R against -0.082R of the control account (+0.346R); ran beside 6 other experiments |
| 13 | a vote on the trend's side opens small when the Manager only waits | `on` | 2026-11-13 | people | promoted | code | 16 trades it changed: +0.184R against -0.155R of the control account (+0.339R); ran beside 7 other experiments |
| 14 | each reader weighed by its record with and against the trend | `on` | 2026-11-13 | people | promoted | code | 30 trades: +0.277R against -0.085R of the control account (+0.361R); ran beside 5 other experiments |
| 15 | the options max-pain level counts only near price and expiry | `on` | 2026-11-13 | people | promoted | code | 30 trades: +0.277R against -0.085R of the control account (+0.361R); ran beside 4 other experiments |
| 16 | a book of long theses built in tranches | `on` | 2026-11-13 | people | active | - | - |
| 17 | the least room a stop must have, in ATR | `2.0` | 2026-11-14 | the loop | active | - | - |
| 18 | targets no further than price measurably runs in the horizon | `on` | 2026-11-16 | people | active | - | - |
| 19 | the trend book may enter while the weekly chart is still neutral | `neutral` | 2026-11-17 | people | active | - | - |
| 20 | more margin in use, with a share kept for the positions held for days and weeks | `on` | 2026-11-17 | people | active | - | - |
| 21 | a reason for caution that has rarely been right no longer stops a trade on the trend's side | `on` | 2026-11-18 | people | active | - | - |
| 22 | a trend position that has run in its favour takes one more leg, with its stop moved to the entry | `on` | 2026-11-18 | people | reverted | people, before its sample was in | - |
| 23 | more of the balance at risk in each position held with the trend for days and weeks | `2.0` | 2026-11-18 | people | reverted | people, before its sample was in | - |
| 24 | more of the balance at risk in each position held with the trend for days and weeks | `4.0` | 2026-11-18 | people | active | - | - |
| 25 | a meaningful share of the balance in each board trade, instead of shrinks stacked to a few dollars | `4.0` | 2026-11-18 | people | active | - | - |
| 26 | how the Manager agent is asked to rule | `director` | 2026-11-19 | people | active | - | - |
| 27 | when the side is right but the place is poor, wait for price at a region, like a resting limit order | `on` | 2026-11-21 | people | active | - | - |
| 28 | one ceiling for the open risk on one side, since BTC, ETH and SOL move together | `0.075` | 2026-11-21 | people | active | - | - |

Experiments run side by side, so a result is shared with the others that ran at the same time; each one is judged on the trades it changed where that can be told apart.

## The accounts, week by week

Mean R per closed trade, with the number of trades. The learning account should pull ahead of the control account if the changes help; the baselines show what the market gave anyone.

| account | 2026-W44 | 2026-W45 | 2026-W46 | 2026-W47 |
|---|---|---|---|---|
| learning account (`council_evolving`) | -0.00 (4) | -0.07 (32) | +0.05 (37) | +0.16 (25) |
| control account (`council`) | -0.13 (6) | -0.02 (36) | -0.24 (58) | -0.10 (51) |
| vote alone, no Manager agent (`council_rules`) | - | +0.32 (17) | +0.29 (23) | +0.29 (22) |
| trend follower (`base_trend`) | - | - | - | +0.32 (20) |
| momentum rule (`base_momentum`) | +0.02 (6) | +0.15 (34) | +0.14 (27) | -0.03 (25) |
| random side (`base_random`) | - | +0.15 (19) | -0.14 (32) | -0.25 (24) |
| always long (`base_long`) | -0.13 (7) | -0.16 (39) | -0.57 (37) | -0.51 (25) |

## What people changed

- Experiments started by people: 27; stopped by people before their sample was in: 6.
- Changes to the control account's code, each sealed with a written reason: 37, on 11 days.
- Code changes shipped per week: 2026-W44: 22, 2026-W45: 70, 2026-W46: 25, 2026-W47: 27.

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
| selfreview | 24 h | the proposal queue | yes |
| promptlab | 24 h | candidate personas, in the shadow only | yes |
| objectives | 24 h | nothing | yes |
| backup | 24 h | nothing | yes |

## What the loop cannot do yet

- Write or ship code. A person reviews and ships every code change.
- Change the control account, a hard risk limit, or the bounds of its own experiments.
- Start most experiments: today people still start the majority, from evidence the loop collects.
- Decide what is published. A person approves every version of this repository.
