# What you can verify

You should not have to take our word for results. This page says what can be checked today and what
cannot yet.

## Checkable now

- **The rules came first, from now on.** The time a commit reaches this public repository cannot be
  backdated. A rule set published here before a test period starts was written before its results.
- **Results include the losers.** [results.json](results.json) lists every closed trade with its entry,
  exit, stop, size and outcome, and [RESULTS.md](RESULTS.md) is computed from the same data.

## Partly checkable

- **Past records were not edited.** Every final record is hashed into an append-only chain, and the chain
  head is published in [audit/seals.jsonl](audit/seals.jsonl). From each published seal on, editing an
  older record would change the chain. The seal itself proves this only once you can recompute it.

## Not checkable yet

- **The rows behind the seals are not published in this phase,** so you cannot recompute the chain
  yourself yet. We plan to publish them in a neutral format.
- **Periods before this repository went public** rest on our word: their dates and results were recorded
  privately. Treat them as a pilot.
- **The E5 rules were published late.** [pre-registrations/E5.md](pre-registrations/E5.md) says it was approved
  on 2026-11-05, when E5 began, but it first reached this repository on 2026-11-20, two weeks into the period.
  For E5 the order "rules first, results after" rests on our word. From the next period on, its rules will be
  published here before it starts.
- **E3 and E4 were edited once after publication,** on 2026-11-04, nine minutes after the first release: the
  names of public market analysts were removed (they are now "market analysts"). No rule changed; the history
  of this repository shows the exact diff. Later amendments are appended with their date, never edited in.
- **Source code is not published in this phase.**

Provider and model names were replaced by the word "AI" throughout these documents, including the
pre-registrations: which AI performs which task changes over time and is not part of what is being tested.
