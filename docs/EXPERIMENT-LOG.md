# Experiment log

What each epoch tried, what it showed, and what changed because of it. Failures stay here.
Numbers per epoch and arm are in [`public/RESULTS.md`](../RESULTS.md); the reasoning behind
each change is in `DECISIONS.md`.

## Phase 0: pilot (E1 to E4, October–November 2026)

The first epochs were short on purpose: each one ran until its measurements exposed a structural
problem, then closed. Their PnL is reported, but no epoch in this phase ran long enough to be
evidence about returns.

### E1: hourly long/short calls (closed, archived)

- **Tried:** each hour, a single long/short decision per asset from an ensemble of rule-based readers.
- **Learned:** a one-shot hourly call has no position management. Nothing could be learned about
  risk, exits or holding. Replaced by a board that builds and manages positions.

### E2: the board (2026-10-31, about 6 hours)

- **Tried:** hourly board meetings: theses, vote by family, Challenger agent, Manager agent, minutes. Risk
  0.75% / 0.40% of balance to the stop by vote outcome. Baselines: always long, 24 h momentum.
- **Learned:**
  - the whales reader ranked wallets by last month's profit, which selects whoever rode the last
    trend: its bias was stuck at −1.00 (it repeated 30-day momentum, not whale skill). Fixed in E3;
  - the board needed a frozen control to measure whether learning helps.

### E3: frozen board vs learning board (2026-10-31 to 2026-11-01, about 1 day)

- **Tried:** two council arms on the same theses, one frozen, one learning vote weights from its
  forward Brier skill and a playbook from post-mortems. Analyst calls from video.
- **Result:** both council arms lost (council −1.16 USDT, evolving −0.60) while the long baselines
  gained (+0.90, +0.91). Tiny sample, but the direction was clear: the board leaned SHORT in a market
  where always-LONG theses hit 77%.
- **Learned (from the new proficiency measurement):**
  - the macro reader was SHORT in 100% of its readings: it compared the Binance long/short ratio,
    structurally above 1.5, to a fixed 1.5, and on weekends it alone decided its family;
  - the technical and timeframe readers correlated +0.85 inside the same family: one voice counted
    twice;
  - two readers were flagged as observers in code but voted in practice;
  - hit rate made a permanent bull look skilled. Analyst skill was redefined as the excess over a
    naive bull.

### E4: learning by regime (from 2026-11-01, planned for at least 21 days)

- **Changed:** macro and technical became observers; personas rewritten; five new observers on
  probation (Coinbase premium, US event risk, stablecoin supply, top traders vs crowd, liquidations);
  the evolving arm learns weights per market regime and its Manager agent reads a code-computed track record.
  Analyst sources widened.
- **Added inside the epoch (measurement only):** grounding report; results in R; publicly
  verifiable audit rows.
- **Early observation (first day, not evidence):** no position in any epoch has reached its first
  target yet. Exits come from epoch changes, horizons and stops tightened by the Manager agent. See the open
  question below.

## Phase 1: E5 (from 2026-11-05, running)

Pre-registered in [pre-registrations/E5.md](../pre-registrations/E5.md). The frozen account keeps its
sealed rules; the learning account changes only through experiments, one lever at a time, each listed with
its result in the loop report. What the first three weeks taught:

### What the frozen account showed

- **Exits threw the winners away.** A replay of the learning account's 96 board trades on 15-minute candles:
  closing half at the first target and moving the stop to entry earned **+0.04R** a trade; letting the
  winner run (stop to entry at +1.5R, then 2R behind the best price, up to 7 days) would have earned
  **+0.87R**. Positive in both halves of the period and for every asset; a tenth of the trades made 62% of
  the result. Across 286 distinct council signals: +0.06R against +0.85R.
- **The side mattered more than anything.** In a falling market, the council's longs lost under every exit
  rule tested; its shorts carried the result.
- **BTC, ETH and SOL stop together.** Three shorts were stopped within two hours in one squeeze: risk on one
  side of the board is one bet, whatever the asset.

### Experiments on the learning account

| lever | what it changes | outcome so far |
|---|---|---|
| shock filter, liquidation-aware stops, confluence, close gate, trend floor, trend calibration, near max pain, stop floor | entries, stops and which reader is trusted where | each +0.19R to +0.36R a trade against the frozen account over 15-34 trades, but they ran together and the learning account already led the frozen one by about 0.3R a trade, so the judge now subtracts that lead (from 2026-11-23) |
| target reach | targets no further than price measurably moves in the horizon | -0.11R against the frozen account: kept off |
| trend book, thesis book, core campaigns | slower books beside the hourly board | running, judged on their own record |
| risk x4 on the board, then x2 and x4 on the trend book | more of the balance at risk | ended: a brake halved it after a 10% fall from the peak, which kept the wins small |
| runner exits | the replay's exit rule above | started 2026-11-25 |
| risk by grade | 7.5% / 5% / 2.5% of the balance to the stop for grades A / B / C, at most 10%, halved 25% under the peak, at most 10% on one side of the board | started 2026-11-25. In the replay, flat 10% risk ended at 716 from 1,000 with a 63% fall; by grade at 1,637 with a 23% fall |
| cycle panel | the Manager agent reads BTC's place in its cycle as data ([studies](STUDIES.md)) | started 2026-11-25 |
| size by cycle phase | a side that has not paid in this phase of a bear market opens smaller | prepared, not started |
| account lock | one bounce hits every short at once, so the account's open profit is protected as a whole ([risk](RISK.md)) | started 2026-12-16 on the learning account and the code-only twin, by the founder's decision rather than by its test. On past trades it kept +141 USDT for the learning account and cut its worst fall from 29% to 19%, but it missed one of its own pre-set checks: two of the three largest accounts never reached the trigger. Code reviews it after 10 episodes and proposes switching it off if it costs money or the fall is not smaller |
| strategy swarm | two private paper accounts run by six code strategies, no AI ([study](../studies/STRATEGY-SWARM.md)) | ended 2026-12-16 by the founder: both accounts lost money |

Risk levels like these are possible only because this is paper money: the point is to learn what a
well-founded trade can carry. They are not a recommendation for real capital.

## Open questions

1. **Entries or exits?** Across E2–E4 no trade reached TP1, and the board tightened stops by hand 11
   times in E4's first day. The first exit replay points mostly at
   **entries**:
   - the council's short entries would have lost more under every looser exit rule;
   - epoch-end closes, not the Manager agent, cut the long baselines' winners.

   This is still a sample of 25 trades.
2. **Is the SHORT bias a reading or a flaw?** Tracked by the grounding and proficiency reports.
3. **Does learning help?** The learning account leads the frozen one in E5 (see the results), but its
   experiments overlap and the sample is small. The primary question of E5 is read after 8 weeks and 200 trades.
4. **Does the cycle change the right size?** The studies say the short's edge fades late in a bear market;
   the cycle experiments measure whether the Manager agent and the sizing can use that.
