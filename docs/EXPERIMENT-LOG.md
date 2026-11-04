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
  Analyst sources widened (Rekt Capital, Forward Guidance per guest, Jordi Visser, Arthur Hayes,
  Michael Howell).
- **Added inside the epoch (measurement only):** grounding report; results in R; publicly
  verifiable audit rows.
- **Early observation (first day, not evidence):** no position in any epoch has reached its first
  target yet. Exits come from epoch changes, horizons and stops tightened by the Manager agent. See the open
  question below.

## Open questions

1. **Entries or exits?** Across E2–E4 no trade reached TP1, and the board tightened stops by hand 11
   times in E4's first day. The first exit replay points mostly at
   **entries**:
   - the council's short entries would have lost more under every looser exit rule;
   - epoch-end closes, not the Manager agent, cut the long baselines' winners.

   This is still a sample of 25 trades.
2. **Is the SHORT bias a reading or a flaw?** Tracked by the grounding and proficiency reports.
3. **Does learning help?** H2 (evolving vs frozen) needs the full 21 days.
